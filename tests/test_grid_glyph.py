"""grid glyph cells: an optional shown symbol per palette entry; no glyph means unchanged output."""
import copy, json, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "probe-run-glyph-grid.toon").read_bytes(), input_format="toon")


def grid(items, **data):
    base = {"title": "格子", "matrix": [[0, 1]], "items": items}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "grid", "data": base}


ITEMS = [{"value": 0, "char": ".", "color": "#eeeeee"}, {"value": 1, "char": "#", "color": "#27865e"}]


class GridGlyphTests(unittest.TestCase):
    def test_fixture_shows_glyphs_in_cells_and_text(self):
        spec = fixture_spec()
        fragment = aa.figure_html(spec)
        self.assertEqual(len(re.findall(r'data-grid-cell-glyph="\d+,\d+"', fragment)), 12)
        self.assertIn('<text data-grid-cell-glyph="1,2" x="', fragment)
        self.assertIn('font-size="0.4" fill="currentColor" text-anchor="middle" dominant-baseline="central" '
                      'aria-hidden="true" pointer-events="none">▲差</text>', fragment)
        self.assertIn('font-size="0.6" fill="currentColor"', fragment)
        self.assertIn("<pre style=\"overflow:auto\">■○▲✓\n■▲▲差✓\n■■▲差✓</pre>", fragment)
        self.assertIn("<title>2 · 編集</title>", fragment)
        self.assertEqual(aa.grid_text(spec["data"]), "■○▲✓\n■▲▲差✓\n■■▲差✓")
        self.assertIsNone(MOTION.search(fragment))
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)

    def test_without_glyph_output_is_unchanged_and_blank_means_unset(self):
        plain = aa.validate_figure(grid(ITEMS))
        blank = aa.validate_figure(grid([dict(ITEMS[0], glyph=""), ITEMS[1]]))
        self.assertEqual(plain, blank)
        self.assertNotIn("glyph", json.dumps(plain))
        self.assertNotIn("data-grid-cell-glyph", aa.figure_html(plain))

    def test_values_and_labels_take_the_cell_text(self):
        items = [dict(ITEMS[0], glyph="○", label="無"), dict(ITEMS[1], glyph="■", label="有")]
        for flags in ({"show_values": True}, {"show_labels": True, "cell_style": "blocks"}):
            with self.subTest(flags=flags):
                fragment = aa.figure_html(grid(items, **flags))
                self.assertNotIn("data-grid-cell-glyph", fragment)
                self.assertIn("○■</pre>", fragment)

    def test_glyph_is_escaped(self):
        fragment = aa.figure_html(grid([dict(ITEMS[0], glyph="<b"), ITEMS[1]]))
        self.assertNotIn("<b<", fragment)
        self.assertIn("&lt;b</text>", fragment)
        self.assertIn("&lt;b#</pre>", fragment)

    def test_invalid_glyphs_are_rejected(self):
        cases = {
            "three characters": [dict(ITEMS[0], glyph="abc"), ITEMS[1]],
            "duplicate": [dict(ITEMS[0], glyph="■"), dict(ITEMS[1], glyph="■")],
            "whitespace": [dict(ITEMS[0], glyph=" "), ITEMS[1]],
            "not text": [dict(ITEMS[0], glyph=1), ITEMS[1]],
        }
        for name, items in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(grid(items))


if __name__ == "__main__":
    unittest.main()
