"""icon-array figure: one glyph repeated, the first lit ones full and the rest faint."""
import re
import unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip

ROOT = Path(__file__).resolve().parents[1]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "growing-icon-frames.toon").read_bytes(), input_format="toon")


def icons(**data):
    base = {"title": "人", "icon": "🧑", "total": 5}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "icon-array", "data": base}


class IconArrayTests(unittest.TestCase):
    def test_frames_fixture_shows_22_then_65(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertEqual(fragment.count('<div class="aa-icons-grid" role="img"'), 2)
        self.assertIn('aria-label="途中：22体（22/65）"', fragment)
        self.assertIn('aria-label="完成：65体（65/65）"', fragment)
        self.assertEqual(fragment.count('<span aria-hidden="true">🧑</span>'), 22 + 65)
        self.assertEqual(fragment.count('<span aria-hidden="true" data-icons-off>🧑</span>'), 43)
        self.assertIn('<figcaption>② 完成</figcaption><figure class="aa-icons"><style>', fragment)
        self.assertIn('<p class="aa-icons-count">65体</p></figure>', fragment)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        assert_figure_round_trip(spec)
        template = aa.figure_html(aa.figure_template("icon-array"))
        self.assertIn('aria-label="Untitled icons：3/10"', template)
        self.assertEqual(template.count(" data-icons-off>"), 7)
        self.assertIsNone(MOTION.search(template))

    def test_defaults_caption_and_bounds(self):
        data = aa.validate_figure(icons(lit=""))["data"]
        self.assertEqual((data["lit"], data["label"]), (5, ""))
        fragment = aa.figure_html(icons(caption="注", lit=0, icon="✓✓"))
        self.assertEqual(fragment.count(" data-icons-off>"), 5)
        self.assertNotIn('<p class="aa-icons-count">', fragment)
        self.assertTrue(fragment.endswith("</div><p>注</p></figure>"))
        self.assertEqual(aa.figure_html(icons(total=200)).count("<span"), 200)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(icons(title=bad, label=bad, caption=bad, icon="<b"))
        self.assertNotIn("<img", fragment)
        self.assertNotIn("<b<", fragment)
        self.assertIn("&lt;b</span>", fragment)

    def test_invalid_arrays_are_rejected(self):
        cases = {
            "total 0": {"total": 0},
            "total 201": {"total": 201},
            "total text": {"total": "5"},
            "lit over total": {"lit": 6},
            "lit negative": {"lit": -1},
            "lit bool": {"lit": True},
            "three glyphs": {"icon": "abc"},
            "empty icon": {"icon": " "},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(icons(**data))
        with self.assertRaises(ValueError):
            aa.validate_figure({"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {
                "title": "x", "frames": [{"label": "a", "icon-array": {"icon": "x", "total": 0}},
                                         {"label": "b", "icon-array": {"icon": "x", "total": 1}}]}})


def test_rows_of_ten_with_the_count_label_and_caption():
    spec = aa.make_figure("icon-array", title="喜んでいる人", icon="🧑", total=23, lit=12, label="12体", caption="途中")
    assert aa.figure_text(spec) == "\n".join([
        "喜んでいる人", "🧑" * 10, "🧑🧑" + "·" * 8, "···", "12体 — 12/23", "途中"])


def test_without_a_label_the_count_stands_alone_and_all_lit_has_no_dots():
    spec = aa.make_figure("icon-array", title="T", icon="●", total=3)
    assert aa.figure_text(spec) == "T\n●●●\n3/3"
    assert aa.figure_text(aa.make_figure("icon-array", title="T", icon="●", total=2, lit=0)) == "T\n··\n0/2"


def test_ansi_writes_the_same_words_and_authored_controls_are_escaped():
    spec = aa.make_figure("icon-array", title="T\u202e", icon="★", total=12, lit=5, label="五")
    plain = aa.figure_text(spec)
    assert "\\u202e" in plain and "\u202e" not in plain
    assert re.sub(r"\x1b\[[0-9;]*m", "", aa.figure_text(spec, color=True)) == plain
    assert aa.figure_render(spec, "text") == plain


def test_icon_array_is_a_text_kind():
    assert "icon-array" in aa._FIGURE_ANSI
    assert "icon-array" in aa._TEXT_KINDS


if __name__ == "__main__":
    unittest.main()
