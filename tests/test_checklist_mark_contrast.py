"""Checklist marks reach 4.5:1 on their real background in both themes, standalone and inside other figures."""
import re, unittest

import ascii_artist as aa

STATES = ("done", "doing", "todo", "blocked", "info")
OLD = {state: aa._CHECKLIST_STYLES[state][1] for state in STATES}
# Backgrounds the marks sit on: page of each theme, bento card panel of each theme, terminal screen.
BACKGROUNDS = {"github-like": "#fff", "modern": "#0d1117", "bento github-like": "#f6f8fa",
               "bento modern": "#101820"}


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


class ChecklistMarkContrastTests(unittest.TestCase):
    def test_light_dark_mark_colours_meet_contrast_on_every_background(self):
        for state in STATES:
            light, dark = re.fullmatch(r"light-dark\((#[0-9a-f]{6}),(#[0-9a-f]{6})\)",
                                       aa._CHECKLIST_MARK_COLORS[state]).groups()
            for name, colour in (("github-like", light), ("bento github-like", light),
                                 ("modern", dark), ("bento modern", dark)):
                with self.subTest(state=state, background=name):
                    self.assertGreaterEqual(contrast(colour, BACKGROUNDS[name]), 4.5)

    def test_markup_keeps_the_old_colour_first_and_adds_only_a_colour(self):
        fragment = aa.figure_html(aa.make_figure("checklist", title="単独", **checklist()))
        for state in STATES:
            self.assertIn('<span aria-label="' + state + '" style="flex:none;font-weight:700;color:' + OLD[state]
                          + ';color:' + aa._CHECKLIST_MARK_COLORS[state] + '">', fragment)
        self.assertNotIn("<style>", fragment)
        self.assertEqual(re.sub(r";color:light-dark\(#[0-9a-f]{6},#[0-9a-f]{6}\)", "", fragment).count("light-dark"), 0)

    def test_terminal_remap_still_targets_the_original_colours(self):
        fragment = aa.figure_html(aa.make_figure("terminal", title="端末", body={"checklist": checklist()}))
        for state in STATES:
            self.assertIn('[style*="color:' + OLD[state] + '"]{color:', fragment)
            self.assertIn("color:" + OLD[state] + ";color:light-dark(", fragment)


if __name__ == "__main__":
    unittest.main()
