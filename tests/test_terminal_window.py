"""terminal figure: a fixed dark window with a command, one figure, a log and a status line."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "advisor-session-terminal.toon").read_bytes(), input_format="toon")


def term(**data):
    base = {"title": "~/app"}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "terminal", "data": base}


def body_of(kind):
    return {key: value for key, value in aa.figure_template(kind)["data"].items() if key != "title"}


def contrast(fg, bg):
    def lum(hex_colour):
        value = hex_colour.lstrip("#")
        value = "".join(c * 2 for c in value) if len(value) == 3 else value
        rgb = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    high, low = sorted((lum(fg), lum(bg)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class TerminalTests(unittest.TestCase):
    def test_fixture_renders_dark_window(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-term"><style>' + aa._TERM_CSS + aa._STRIP_CSS
                                            + aa._STRIP_EXTRA_CSS + '</style>'))
        self.assertIn('<figcaption class="aa-term-bar"><span class="aa-term-dots" aria-hidden="true">'
                      '<i></i><i></i><i></i></span>~/app · zsh</figcaption><div class="aa-term-screen">'
                      '<p class="aa-term-cmd"><code>claude --model sonnet --advisor opus</code></p>'
                      '<div class="aa-strip-box">', fragment)
        self.assertEqual(fragment.count('role="meter"'), 3)
        self.assertEqual(fragment.count('class="aa-strip-tick"'), 3)
        self.assertIn('<ol class="aa-term-log" aria-label="ログ"><li><time>23:49:02</time>'
                      '<b style="--aa-c:#6cc4e0">search</b><span>mapped 4 modules</span></li>', fragment)
        self.assertIn('<ul class="aa-term-status" aria-label="状態"><li>subagents <b style="--aa-c:#6cc4e0">[3/3]</b></li>',
                      fragment)
        self.assertTrue(fragment.endswith('<p class="aa-term-note">投稿の画面を書き起こした説明用の値で、計測値ではない。</p>'
                                          '</div></figure>'))
        self.assertNotIn("aa-term-legend\"", fragment)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_fixed_colours_meet_contrast(self):
        self.assertGreaterEqual(contrast(aa._TERM_FG, aa._TERM_BG), 7)
        for name, colour in aa._TERM_TONES.items():
            with self.subTest(tone=name):
                self.assertGreaterEqual(contrast(colour, aa._TERM_BG), 4.5)
        self.assertIn(".aa-term{--ui-bg:" + aa._TERM_BG + ";--ui-fg:" + aa._TERM_FG + ";", aa._TERM_CSS)
        self.assertIn("background:" + aa._TERM_BG + ";color:" + aa._TERM_FG + ";", aa._TERM_CSS)
        for old, new in aa._TERM_REMAP:
            self.assertIn(f'[style*="--aa-c:{old}"]{{--aa-c:{aa._TERM_TONES[new]}!important}}', aa._TERM_CSS)
            self.assertIn(f'[style*="color:{old}"]{{color:{aa._TERM_TONES[new]}!important}}', aa._TERM_CSS)

    def test_sequence_badges_inside_terminal_meet_contrast(self):
        """Effective colours: the badge fill after the terminal remap, and the badge text the terminal overrides."""
        tones = list(aa._TERM_TONES)
        sequence = {"actors": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                    "messages": [{"from": "a", "to": "b", "label": t, "tone": t} for t in tones]}
        fragment = aa.figure_html(term(body={"sequence": sequence}))
        rule = re.search(r"(?<!screen )\.aa-seq-msg b\{([^}]*)\}", fragment).group(1)
        self.assertIn("background:var(--aa-c)", rule)
        override = re.search(r"\.aa-term-screen \.aa-seq-msg b\{color:(#[0-9a-f]{6})\}", fragment)
        badge = override.group(1) if override else re.search(r"color:(#[0-9a-f]{3,6})", rule).group(1)
        remap = dict(aa._TERM_REMAP)
        ratios = {}
        for number, tone in enumerate(tones, 1):
            shared = aa._BOARD_SOLID[tone]
            fill = re.search(rf'data-seq-message="{number}" style="[^"]*--aa-c:([^;"]+)', fragment)
            self.assertIsNotNone(fill, tone)
            self.assertEqual(fill.group(1), shared)
            if shared.startswith("var("):
                # A tone written as a page variable takes the value the terminal pins for it.
                name = shared[4:].split(",")[0].strip()
                effective = re.search(re.escape(name) + r":(#[0-9a-f]{6})", aa._TERM_CSS).group(1)
            else:
                light = aa._TERM_TONES[remap[shared]] if shared in remap else shared
                remapped = shared in remap and f'[style*="--aa-c:{shared}"]{{--aa-c:{light}!important}}' in fragment
                effective = light if remapped else shared
            ratios[tone] = round(contrast(badge, effective), 2)
        print("badge", badge, ratios)
        for tone, ratio in ratios.items():
            with self.subTest(tone=tone):
                self.assertGreaterEqual(ratio, 4.5)

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("terminal"))
        self.assertIn('<code>echo ok</code></p><ol class="aa-term-log"', template)
        self.assertIn('<b style="--aa-c:#9aa4b5">shell</b>', template)

    def test_other_bodies_keep_their_title_for_screen_readers(self):
        for kind, marker in (("tree", '<ul role="list"'), ("sequence", 'class="aa-seq"'),
                             ("checklist", 'class="ascii-artist-checklist"')):
            with self.subTest(kind=kind):
                fragment = aa.figure_html(term(body={kind: body_of(kind)}))
                self.assertIn('</figcaption><div class="aa-term-screen"><div class="aa-term-figure"><figure', fragment)
                self.assertIn(marker, fragment)
                self.assertNotIn(aa._STRIP_CSS, fragment)
        self.assertEqual(aa.figure_html(term()).count("<li>"), 0)

    def test_defaults_legend_and_limits(self):
        data = aa.validate_figure(term(command="", log=[{"time": "1", "actor": "a", "text": "b", "tone": ""}]))["data"]
        self.assertEqual(data, {"title": "~/app", "log": [{"time": "1", "actor": "a", "text": "b", "tone": "neutral"}],
                                "status": [], "legend": []})
        legend = [{"key": str(i), "label": f"L{i}", "tone": "danger", "mark": "●"} for i in range(8)]
        fragment = aa.figure_html(term(legend=legend, caption=""))
        self.assertIn('<ul class="aa-term-legend" aria-label="凡例"><li><span aria-hidden="true" '
                      'style="--aa-c:#f07a7a">●</span>L0</li>', fragment)
        self.assertTrue(fragment.endswith("</ul></div></figure>"))
        log = [{"time": "00:00", "actor": "a", "text": "t"}] * 40
        status = [{"key": "k", "value": "v"}] * 8
        fragment = aa.figure_html(term(log=log, status=status))
        self.assertEqual(fragment.count("<time>"), 40)
        self.assertEqual(fragment.count("<li>k <b"), 8)

    def test_terminal_can_be_a_frame_body(self):
        self.assertIn("terminal", aa._FRAME_BODIES)
        frames = {"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {"title": "4コマ", "frames": [
            {"label": "相談", "terminal": {"command": "ask opus"}},
            {"label": "並列", "terminal": {"body": {"tree": body_of("tree")}}}]}}
        fragment = aa.figure_html(frames)
        self.assertEqual(fragment.count('<figure class="aa-term">'), 2)
        self.assertIn('<figcaption>① 相談</figcaption><figure class="aa-term">', fragment)
        self.assertIsNone(MOTION.search(fragment))

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(term(title=bad, command=bad, caption=bad,
                                       log=[{"time": bad[:16], "actor": bad[:24], "text": bad}],
                                       status=[{"key": bad, "value": bad}],
                                       legend=[{"key": "k", "label": bad, "tone": "info", "mark": "<"}]))
        self.assertNotIn("<img", fragment)
        self.assertIn('<span aria-hidden="true" style="--aa-c:#6cc4e0">&lt;</span>', fragment)

    def test_invalid_terminals_are_rejected(self):
        line = {"time": "1", "actor": "a", "text": "t"}
        mark = {"key": "k", "label": "l", "tone": "info", "mark": "●"}
        cases = {
            "41 log lines": {"log": [line] * 41},
            "9 status": {"status": [{"key": "k", "value": "v"}] * 9},
            "9 legend": {"legend": [dict(mark, key=str(i)) for i in range(9)]},
            "duplicate legend key": {"legend": [mark, mark]},
            "legend mark 3": {"legend": [dict(mark, mark="abc")]},
            "legend tone missing": {"legend": [{"key": "k", "label": "l", "mark": "●"}]},
            "log text": {"log": "a"},
            "log time number": {"log": [dict(line, time=1)]},
            "log actor 25": {"log": [dict(line, actor="a" * 25)]},
            "log tone": {"log": [dict(line, tone="pink")]},
            "log extra": {"log": [dict(line, at="now")]},
            "status text": {"status": "a"},
            "status tone": {"status": [{"key": "k", "value": "v", "tone": "pink"}]},
            "legend text": {"legend": "a"},
            "command newline": {"command": "a\nb"},
            "body two": {"body": {"tree": body_of("tree"), "sequence": body_of("sequence")}},
            "body grid": {"body": {"grid": body_of("grid")}},
            "body text": {"body": {"tree": "x"}},
            "body list": {"body": []},
            "body cards diagram": {"body": {"diagram": {"nodes": [], "edges": []}}},
            "body bad tree": {"body": {"tree": {"nodes": []}}},
            "top field": {"theme": "light"},
            "blink": {"cursor": "blink"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(term(**data))


if __name__ == "__main__":
    unittest.main()
