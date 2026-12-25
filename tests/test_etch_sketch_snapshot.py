"""Etch A Sketch text snapshot: schematic projection of FFSS samples only."""

import unittest

from scripts.etch_sketch_snapshot import (
    SCHEMA,
    etch_sketch_snapshot_record,
    etch_sketch_text_snapshot,
)


def sample(x, y, vis=1.0):
    return {"step": 0.0, "x": x, "y": y, "trace_visibility": vis, "erase_amount": 0.0}


class SnapshotTests(unittest.TestCase):
    def test_empty_samples_blank_grid_centre_stylus(self):
        text = etch_sketch_text_snapshot([], cols=10, rows=5)
        lines = text.splitlines()
        self.assertEqual(len(lines), 7)
        self.assertEqual(lines[0], "+" + "-" * 10 + "+")
        self.assertEqual(lines[-1], lines[0])
        self.assertEqual(text.count("O"), 1)
        self.assertIn("O", lines[3])  # centre row of 5

    def test_sparse_samples_interpolate_into_a_line(self):
        text = etch_sketch_text_snapshot(
            [sample(0.0, 150.0), sample(400.0, 150.0)], cols=20, rows=5
        )
        middle = text.splitlines()[3]
        # Every interior cell of the middle row carries trace or the stylus.
        self.assertNotIn(" ", middle[1:-1])
        self.assertTrue(middle.endswith("O|"))  # stylus at last sample

    def test_visibility_selects_glyph_darkness(self):
        fresh = etch_sketch_text_snapshot(
            [sample(40.0, 150.0, 1.0), sample(360.0, 150.0, 1.0)], cols=10, rows=5
        )
        erased = etch_sketch_text_snapshot(
            [sample(40.0, 30.0, 0.1), sample(360.0, 270.0, 0.1)],
            cols=10,
            rows=5,
            final_x=200.0,
            final_y=150.0,
        )
        self.assertIn("@", fresh)
        self.assertNotIn("@", erased)
        self.assertIn(".", erased)

    def test_out_of_range_coordinates_clamp_to_border(self):
        text = etch_sketch_text_snapshot(
            [sample(-50.0, -50.0), sample(999.0, 999.0)], cols=10, rows=5
        )
        self.assertIn("@", text.splitlines()[1])
        self.assertTrue(text.splitlines()[-2].endswith("O|"))

    def test_record_consumes_ffss_result_shape_deterministically(self):
        result = {
            "width": 400.0,
            "height": 300.0,
            "final_x": 300.0,
            "final_y": 75.0,
            "final_trace_visibility": 0.65,
            "samples": [sample(200.0, 150.0), sample(300.0, 75.0, 0.65)],
        }
        record = etch_sketch_snapshot_record(result, cols=16, rows=6)
        self.assertEqual(record["schema"], SCHEMA)
        self.assertEqual(record["sample_count"], 2)
        self.assertEqual(record["final_trace_visibility"], 0.65)
        self.assertEqual(record, etch_sketch_snapshot_record(result, cols=16, rows=6))

    def test_one_recorded_move_starts_at_the_reported_origin(self):
        record = etch_sketch_snapshot_record({
            "width": 100, "height": 100,
            "initial_sample": sample(50, 50, 0),
            "samples": [sample(70, 50)],
        }, cols=10, rows=10)
        self.assertIn("@@O", record["text"].splitlines()[6])
        self.assertEqual(record["sample_count"], 1)
        self.assertFalse(record["samples_truncated"])

    def test_shake_fades_old_stroke_but_not_later_stroke(self):
        result = {
            "width": 100, "height": 100,
            "initial_sample": sample(50, 50, 0),
            "samples": [sample(70, 50), {**sample(70, 50, 0.88), "erase_amount": 0.12},
                        sample(70, 80)],
        }
        rows = etch_sketch_snapshot_record(result, cols=10, rows=10)["text"].splitlines()
        self.assertEqual(rows[6][6:9], "##@")
        self.assertEqual(rows[8][8], "@")
        self.assertEqual(rows[9][8], "O")

    def test_truncated_snapshot_uses_only_recorded_prefix(self):
        result = {
            "width": 100, "height": 100, "final_x": 90, "final_y": 90,
            "initial_sample": sample(50, 50, 0), "samples": [sample(70, 50)],
            "samples_truncated": True,
        }
        record = etch_sketch_snapshot_record(result, cols=10, rows=10)
        self.assertTrue(record["samples_truncated"])
        rows = record["text"].splitlines()
        self.assertEqual(rows[6][6:9], "@@O")
        self.assertEqual(rows[10][10], " ")

    def test_invalid_replay_fields_are_rejected(self):
        for result in ({"initial_sample": None}, {"samples_truncated": "true"},
                       {"samples": [{**sample(70, 50), "erase_amount": 1.1}]}):
            with self.subTest(result=result), self.assertRaises(ValueError):
                etch_sketch_snapshot_record(result)

    def test_validation_rejects_bad_inputs(self):
        for bad_samples in (
            [sample(0.0, 0.0, 1.5)],
            [sample(float("nan"), 0.0)],
            [{"x": True, "y": 0.0}],
            ["not-a-dict"],
        ):
            with self.assertRaises(ValueError):
                etch_sketch_text_snapshot(bad_samples)
        for kwargs in ({"cols": 3}, {"cols": 201}, {"rows": 2}, {"width": 0.0}):
            with self.assertRaises(ValueError):
                etch_sketch_text_snapshot([], **kwargs)
        with self.assertRaises(ValueError):
            etch_sketch_snapshot_record({"final_trace_visibility": 2.0})


if __name__ == "__main__":
    unittest.main()
