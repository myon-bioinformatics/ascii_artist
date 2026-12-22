"""Checklist marks reach 4.5:1 on their real background in both themes, standalone and inside other figures,
with or without a color-scheme on the page."""
import re, unittest

import ascii_artist as aa

STATES = ("done", "doing", "todo", "blocked", "info")
OLD = {state: aa._CHECKLIST_STYLES[state][1] for state in STATES}
CHIP = "#fff"


def contrast(fg, bg):
    def lum(hex_colour):
        value = hex_colour.lstrip("#")
        if len(value) == 3:
            value = "".join(ch * 2 for ch in value)
        rgb = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    high, low = sorted((lum(fg), lum(bg)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def checklist():
    return {"sections": [{"heading": "今日", "items": [{"label": "項目", "state": s} for s in STATES]}]}


def mark_style(state):
    return ('style="flex:none;font-weight:700;color:' + OLD[state] + ';color:'
            + aa._CHECKLIST_MARK_COLORS[state] + aa._CHECKLIST_CHIP + '"')


class ChecklistMarkContrastTests(unittest.TestCase):
    def test_mark_colours_meet_contrast_on_their_white_chip(self):
        self.assertIn("background:#fff", aa._CHECKLIST_CHIP)
        for state in STATES:
            with self.subTest(state=state):
                self.assertRegex(aa._CHECKLIST_MARK_COLORS[state], r"^#[0-9a-f]{6}$")
                self.assertGreaterEqual(contrast(aa._CHECKLIST_MARK_COLORS[state], CHIP), 4.5)

    def test_the_chip_is_a_square_as_tall_as_a_line(self):
        """#763: the white chip around a mark was as tall as the line and as narrow as the glyph (a stretched checkbox)."""
        self.assertIn("inline-size:1.5em;block-size:1.5em", aa._CHECKLIST_CHIP)
        self.assertIn("display:inline-grid;place-items:center", aa._CHECKLIST_CHIP)

    def test_marks_do_not_depend_on_color_scheme(self):
        fragment = aa.figure_html(aa.make_figure("checklist", title="単独", **checklist()))
        bento = aa.figure_html(aa.make_figure("bento", title="格子", cards=[
            {"id": "c", "label": "tasks", "body": {"checklist": checklist()}}]))
        self.assertNotIn("light-dark", fragment)
        self.assertNotIn("light-dark", bento)

    def test_markup_keeps_the_old_colour_first_and_adds_only_colour(self):
        fragment = aa.figure_html(aa.make_figure("checklist", title="単独", **checklist()))
        for state in STATES:
            self.assertIn('<span aria-label="' + state + '" ' + mark_style(state) + '>', fragment)
        self.assertNotIn("<style>", fragment)
        stripped = re.sub(r";color:#[0-9a-f]{6}" + re.escape(aa._CHECKLIST_CHIP), "", fragment)
        for state in STATES:
            self.assertIn('style="flex:none;font-weight:700;color:' + OLD[state] + '"', stripped)

    def test_terminal_remap_still_targets_the_original_colours_and_clears_the_chip(self):
        fragment = aa.figure_html(aa.make_figure("terminal", title="端末", body={"checklist": checklist()}))
        for state in STATES:
            self.assertIn('[style*="color:' + OLD[state] + '"]{color:', fragment)
            self.assertIn("color:" + OLD[state] + ";color:" + aa._CHECKLIST_MARK_COLORS[state] + ";", fragment)
        self.assertIn(".aa-term-screen .ascii-artist-checklist [data-state]>span[aria-label]{background:transparent!important}",
                      fragment)


if __name__ == "__main__":
    unittest.main()
