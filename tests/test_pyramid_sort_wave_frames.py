"""Pyramid Sort Wave logical frames: deterministic, phase-split, wall-clock free (parent #684)."""

import contextlib
import io
import json
import os
import random
import sys
import tempfile
import unittest
from dataclasses import asdict, fields
from unittest import mock

from scripts.pyramid_sort_wave_frames import FRAME_SCHEMA, build_frames, iter_frame_timeline, main



def trace(status="sorted", algorithm="merge_sort", bar_count=280, operations=4321):
    """A `pyramid-sort-wave/v1` record shaped like FFSS's SortTrace (280 bars by default, as FFSS emits)."""
    shuffled = list(range(bar_count))
    random.Random(42).shuffle(shuffled)
    final = sorted(shuffled) if status == "sorted" else shuffled[::-1]
    return {
        "schema": "pyramid-sort-wave/v1",
        "algorithm": algorithm,
        "bar_count": bar_count,
        "seed": 42,
        "status": status,
        "operations": operations,
        "step_cap": None if status == "sorted" else 1000,
        "checkpoints": [
            {"op": 0, "order": shuffled},
            {"op": operations // 2, "order": shuffled[::-1]},
            {"op": operations, "order": final},
        ],
    }


class DeterminismTests(unittest.TestCase):
    def test_same_input_gives_identical_frames(self):
        first = [asdict(f) for f in build_frames(trace())]
        second = [asdict(f) for f in build_frames(trace())]
        self.assertEqual(first, second)
        self.assertEqual(
            json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True)
        )

    def test_timeline_is_concatenation_of_per_trace_frames(self):
        traces = [trace(algorithm="merge_sort"), trace("capped", algorithm="bogo_sort")]
        timeline = [asdict(f) for f in iter_frame_timeline(traces)]
        expected = [asdict(f) for t in traces for f in build_frames(t)]
        self.assertEqual(timeline, expected)

    def test_frames_do_not_alias_trace_orders(self):
        record = trace()
        frames = build_frames(record)
        snapshot = [list(f.order) for f in frames if f.phase == "sorting"]
        for cp in record["checkpoints"]:
            cp["order"].reverse()
        self.assertEqual([f.order for f in frames if f.phase == "sorting"], snapshot)


class PhaseTests(unittest.TestCase):
    def test_sorting_then_wave_with_contiguous_logical_indices(self):
        frames = build_frames(trace())
        phases = [f.phase for f in frames]
        self.assertEqual(phases, ["sorting"] * 3 + ["wave"] * 280)
        self.assertEqual([f.frame_index for f in frames], list(range(len(frames))))
        self.assertTrue(all(f.schema == FRAME_SCHEMA for f in frames))
        self.assertTrue(all(f.algorithm == "merge_sort" for f in frames))

    def test_sorting_frames_carry_checkpoint_op_and_order(self):
        record = trace()
        sorting = [f for f in build_frames(record) if f.phase == "sorting"]
        self.assertEqual(
            [(f.op, f.order) for f in sorting],
            [(cp["op"], cp["order"]) for cp in record["checkpoints"]],
        )
        self.assertTrue(all(f.sweep_index is None for f in sorting))

    def test_no_wall_clock_fields(self):
        names = {f.name for f in fields(build_frames(trace())[0])}
        self.assertEqual(
            names,
            {"schema", "algorithm", "phase", "frame_index", "op", "sweep_index", "order"},
        )
        for frame in build_frames(trace()):
            for key, value in asdict(frame).items():
                self.assertNotIsInstance(value, float, key)

    def test_capped_trace_has_no_wave(self):
        frames = build_frames(trace("capped", algorithm="bogo_sort", operations=1000))
        self.assertEqual({f.phase for f in frames}, {"sorting"})
        self.assertEqual(len(frames), 3)

    def test_unsupported_schema_rejected(self):
        record = trace()
        record["schema"] = "pyramid-sort-wave/v0"
        with self.assertRaises(ValueError):
            build_frames(record)


class WaveSweepTests(unittest.TestCase):
    def test_wave_sweeps_every_bar_in_order(self):
        wave = [f for f in build_frames(trace()) if f.phase == "wave"]
        self.assertEqual([f.sweep_index for f in wave], list(range(280)))
        self.assertEqual(wave[0].sweep_index, 0)
        self.assertEqual(wave[-1].sweep_index, 279)

    def test_wave_frames_hold_final_op_and_no_order(self):
        wave = [f for f in build_frames(trace(operations=777)) if f.phase == "wave"]
        self.assertTrue(all(f.op == 777 for f in wave))
        self.assertTrue(all(f.order is None for f in wave))

    def test_wave_length_follows_bar_count(self):
        wave = [f for f in build_frames(trace(bar_count=8)) if f.phase == "wave"]
        self.assertEqual([f.sweep_index for f in wave], list(range(8)))


class CliTests(unittest.TestCase):
    def run_main(self, *argv):
        records = [trace(), trace("capped", algorithm="bogo_sort", operations=1000)]
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "traces.jsonl")
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(json.dumps(r) for r in records) + "\n\n")
            out = io.StringIO()
            with mock.patch.object(sys, "argv", ["pyramid_sort_wave_frames", path, *argv]):
                with contextlib.redirect_stdout(out):
                    main()
        return out.getvalue().splitlines()

    def test_summary_counts_phases(self):
        lines = self.run_main("--summary")
        self.assertEqual(len(lines), 2)
        self.assertIn("sorting_frames=  3 | wave_frames=280", lines[0])
        self.assertIn("sorting_frames=  3 | wave_frames=  0", lines[1])

    def test_jsonl_stream_is_the_timeline(self):
        lines = self.run_main()
        self.assertEqual(len(lines), 3 + 280 + 3)
        rows = [json.loads(line) for line in lines]
        self.assertEqual([r["frame_index"] for r in rows[: 3 + 280]], list(range(3 + 280)))
        self.assertEqual([r["frame_index"] for r in rows[3 + 280 :]], [0, 1, 2])


if __name__ == "__main__":
    unittest.main()
