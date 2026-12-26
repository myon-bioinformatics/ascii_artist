"""Tab rows (A10): terminal tabs beside the title and frames labels drawn as tabs; plain text, one active."""
import re, unittest

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, contrast

CONTROLS = re.compile(r"<(a|button|input|label|select)\b|tabindex|role=\"tab", re.IGNORECASE)
TABS = [{"label": "Mobile"}, {"label": "Tablet", "active": True}, {"label": "Laptop", "active": False}]


def term(**data):
    return {"schema": aa.FIGURE_SCHEMA, "kind": "terminal", "data": {"title": "bento.css", **data}}


def frames(**data):
    checklist = {"sections": [{"heading": "h", "items": [{"label": "i", "state": "done"}]}]}
    return {"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {"title": "幅ごと", "frames": [
        {"label": "Base", "checklist": checklist}, {"label": "≥480", "checklist": checklist}], **data}}


class TabRowTests(unittest.TestCase):
    def test_terminal_tabs_follow_the_title(self):
        fragment = aa.figure_html(term(tabs=TABS))
        self.assertIn(aa._TERM_CSS + aa._TABS_CSS + '</style>', fragment)
        self.assertIn('<i></i><i></i><i></i></span>bento.css<span class="aa-tabs"><span>Mobile</span>'
                      '<span aria-current="true">Tablet</span><span>Laptop</span></span></figcaption>', fragment)
        self.assertEqual(fragment.count('aria-current="true"'), 1)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))
        data = aa.validate_figure(term(tabs=TABS))["data"]
        self.assertEqual(data["tabs"], [{"label": "Mobile", "active": False}, {"label": "Tablet", "active": True},
                                        {"label": "Laptop", "active": False}])
        self.assertEqual(aa.validate_figure(term(**data))["data"], data)
        self.assertNotIn(aa._TABS_CSS, aa.figure_html(term()))

    def test_terminal_tab_colours_meet_contrast(self):
        bar = re.search(r"\.aa-term-bar\{[^}]*background:var\((--[\w-]+)\);color:var\((--[\w-]+)\)", aa._TERM_CSS)
        active = re.search(r"\.aa-term-bar \.aa-tabs>\[aria-current\]\{color:var\((--[\w-]+)\)\}", aa._TABS_CSS)
        for theme, colours in aa._TERM_PALETTES.items():
            with self.subTest(theme=theme):
                self.assertGreaterEqual(contrast(colours[bar.group(2)], colours[bar.group(1)]), 4.5)
                self.assertGreaterEqual(contrast(colours[active.group(1)], colours[bar.group(1)]), 4.5)

    def test_frames_labels_as_tabs(self):
        fragment = aa.figure_html(frames(tabs=True))
        self.assertIn(aa._FRAMES_CSS + aa._TABS_CSS + '</style>', fragment)
        self.assertIn('<figcaption>① <span class="aa-tabs"><span aria-current="true">Base</span><span>≥480</span></span>'
                      '</figcaption>', fragment)
        self.assertIn('<figcaption>② <span class="aa-tabs"><span>Base</span><span aria-current="true">≥480</span></span>'
                      '</figcaption>', fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertEqual(aa.validate_figure(frames(tabs=True))["data"]["tabs"], True)
        for off in (frames(tabs=False), frames(tabs=""), frames()):
            with self.subTest(spec=off["data"].get("tabs")):
                self.assertNotIn("tabs", aa.validate_figure(off)["data"])
                self.assertNotIn("aa-tabs", aa.figure_html(off))

    def test_labels_are_escaped(self):
        bad = "<img src=x>"
        fragment = aa.figure_html(term(tabs=[{"label": bad, "active": True}]))
        self.assertNotIn("<img", fragment)
        self.assertIn('<span aria-current="true">&lt;img src=x&gt;</span>', fragment)

    def test_invalid_tabs_are_rejected(self):
        cases = {
            "empty": {"tabs": []},
            "7 tabs": {"tabs": [{"label": "t"}] * 6 + [{"label": "u", "active": True}]},
            "not a list": {"tabs": "Mobile"},
            "no active": {"tabs": [{"label": "a"}, {"label": "b"}]},
            "two active": {"tabs": [{"label": "a", "active": True}, {"label": "b", "active": True}]},
            "active text": {"tabs": [{"label": "a", "active": "true"}]},
            "label 41": {"tabs": [{"label": "x" * 41, "active": True}]},
            "empty label": {"tabs": [{"label": " ", "active": True}]},
            "href": {"tabs": [{"label": "a", "active": True, "href": "https://example.com"}]},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(term(**data))
        for bad in ("yes", 1, [{"label": "a", "active": True}]):
            with self.subTest(frames_tabs=bad):
                with self.assertRaises(ValueError):
                    aa.validate_figure(frames(tabs=bad))


if __name__ == "__main__":
    unittest.main()
