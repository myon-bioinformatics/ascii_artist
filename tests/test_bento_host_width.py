"""bento and hub keep a width inside a shrink-to-fit parent; checklist marks inside a bento card meet 4.5:1."""
import re, unittest

import ascii_artist as aa

STATES = ("done", "doing", "todo", "blocked", "info")
PANELS = {"light": "#f6f8fa", "dark": "#101820"}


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


class BentoHostWidthTests(unittest.TestCase):
    def test_bento_and_hub_fill_their_parent_and_size_a_shrink_to_fit_host(self):
        bento = aa.figure_html(aa.make_figure("bento", title="格子", cards=[{"id": "a", "label": "A"}]))
        hub = aa.figure_html(aa.make_figure("bento", title="囲み", layout="hub", cards=[
            {"id": "a", "label": "A"}, {"id": "b", "label": "B"}], center={"ui-mock": {"parts": [{"kind": "text", "text": "中"}]}}))
        for fragment in (bento, hub):
            self.assertIn(aa._BENTO_HOST_CSS, fragment)
        self.assertIn(".aa-bento{container-type:inline-size;min-width:0;max-width:100%;width:100%;", bento)
        self.assertIn(".aa-hub{container-type:inline-size;min-width:0;max-width:100%;width:100%;", hub)
        self.assertIn(":has(> :is(.aa-bento,.aa-hub)){width:100%;min-width:0;box-sizing:border-box}", aa._BENTO_HOST_CSS)
        self.assertIn(":where(table):has(:is(.aa-bento,.aa-hub)){width:100%}", aa._BENTO_HOST_CSS)


class BentoChecklistContrastTests(unittest.TestCase):
    def test_marks_inside_bento_cards_meet_contrast_in_both_schemes(self):
        fragment = aa.figure_html(aa.make_figure("bento", title="格子", cards=[
            {"id": "c", "label": "tasks", "body": {"checklist": checklist()}}]))
        self.assertIn(aa._BENTO_CHECKLIST_CSS, fragment)
        for state in STATES:
            with self.subTest(state=state):
                rule = re.search(r'\[data-state="' + state + r'"\]>span\[aria-label\]\{color:(#[0-9a-f]{6})!important\}',
                                 fragment)
                self.assertIsNotNone(rule, state)
                # Marks sit on their own white chip, so the chip is the background in both schemes.
                self.assertGreaterEqual(contrast(rule.group(1), "#fff"), 4.5)
                # The inline colour of the standalone mark is still in the markup; only CSS overrides it.
                self.assertIn('style="flex:none;font-weight:700;color:' + aa._CHECKLIST_STYLES[state][1] + ';color:'
                              + aa._CHECKLIST_MARK_COLORS[state] + aa._CHECKLIST_CHIP + '"', fragment)

    def test_standalone_checklist_keeps_its_original_inline_colours_first(self):
        fragment = aa.figure_html(aa.make_figure("checklist", title="単独", **checklist()))
        # Standalone marks now carry a dark colour on a white chip after their original inline colour.
        self.assertNotIn("aa-bento", fragment)
        for state in STATES:
            self.assertIn('style="flex:none;font-weight:700;color:' + aa._CHECKLIST_STYLES[state][1] + ';color:'
                          + aa._CHECKLIST_MARK_COLORS[state] + aa._CHECKLIST_CHIP + '"', fragment)
        plain = aa.figure_html(aa.make_figure("bento", title="格子", cards=[{"id": "a", "label": "A"}]))
        self.assertNotIn("light-dark", plain)


if __name__ == "__main__":
    unittest.main()
