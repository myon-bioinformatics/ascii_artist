"""icon-array figure: one glyph repeated, the first lit ones full and the rest faint."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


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
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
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


if __name__ == "__main__":
    unittest.main()
