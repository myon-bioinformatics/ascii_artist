"""terminal figure: a window on its own ground (theme) with a command, one figure, a log and a status line."""
import re, unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip, contrast

ROOT = Path(__file__).resolve().parents[1]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "advisor-session-terminal.toon").read_bytes(), input_format="toon")


def term(**data):
    base = {"title": "~/app"}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "terminal", "data": base}


def body_of(kind):
    return {key: value for key, value in aa.figure_template(kind)["data"].items() if key != "title"}


class TerminalTests(unittest.TestCase):
    def test_fixture_renders_window(self):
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
                      '<b style="--aa-c:var(--aa-info)">search</b><span>mapped 4 modules</span></li>', fragment)
        self.assertIn('<ul class="aa-term-status" aria-label="状態"><li>subagents <b style="--aa-c:var(--aa-info)">[3/3]</b></li>',
                      fragment)
        self.assertTrue(fragment.endswith('<p class="aa-term-note">投稿の画面を書き起こした説明用の値で、計測値ではない。</p>'
                                          '</div></figure>'))
        self.assertNotIn("aa-term-legend\"", fragment)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_every_theme_meets_contrast(self):
        """WCAG AA in every palette for each pair the CSS makes: a tone or the text on the ground, on the title bar,
        on a tint of a tone (tree tag 12%, actor and strip node 10%, branch 16%) and the ground as ink on a solid tone."""
        def mix(top, ground, share):
            pairs = zip(*(bytes.fromhex(colour[1:]) for colour in (top, ground)))
            return "#" + "".join(f"{round(a * share + b * (1 - share)):02x}" for a, b in pairs)

        self.assertEqual(set(aa._TERM_PALETTES), {"dark", "light", "green", "amber", "blue"})
        for theme, colours in aa._TERM_PALETTES.items():
            self.assertEqual(tuple(colours), aa._TERM_VARS)
            ground, text, bar = colours["--ui-bg"], colours["--ui-fg"], colours["--aa-bar"]
            with self.subTest(theme=theme):
                self.assertGreaterEqual(contrast(text, ground), 7)
                for name in ("--ui-fg", "--ui-muted"):
                    self.assertGreaterEqual(contrast(colours[name], bar), 4.5)
                    self.assertGreaterEqual(contrast(colours[name], colours["--ui-panel"]), 4.5)
            for tone, name in aa._TERM_TONES.items():
                with self.subTest(theme=theme, tone=tone):
                    colour = colours[name]
                    self.assertGreaterEqual(contrast(colour, ground), 4.5)           # also the ground as ink on it
                    self.assertGreaterEqual(contrast(colour, mix(colour, ground, .12)), 4.5)
                    self.assertGreaterEqual(contrast(text, mix(colour, ground, .16)), 4.5)

    def test_the_css_uses_the_palettes_and_nothing_else(self):
        css = aa._TERM_CSS + aa._TERM_FRAMES_CSS + aa._TERM_CHECKLIST_CSS + aa._TABS_CSS
        pairs = ";".join(f"{name}:light-dark({aa._TERM_PALETTES['light'][name]},{aa._TERM_PALETTES['dark'][name]})"
                         for name in aa._TERM_VARS)
        self.assertEqual(aa._TERM_CSS.count(".aa-term{" + pairs + ";"), 1)
        self.assertEqual(css.count(".aa-term{"), 1)
        self.assertIn("background:var(--ui-bg);color:var(--ui-fg)}", aa._TERM_CSS)
        screen, paper = aa._TERM_CSS.split("@media screen{\n")[1].split("}\n@media print{")
        self.assertIn(".aa-term-dark{color-scheme:dark}\n.aa-term-light{color-scheme:light}\n", screen)
        for theme in ("green", "amber", "blue"):
            self.assertIn(f".aa-term-{theme}{{color-scheme:dark;"
                          + ";".join(f"{k}:{v}" for k, v in aa._TERM_PALETTES[theme].items()) + "}\n", screen)
        self.assertEqual(paper, ".aa-term,.aa-term-screen{color-scheme:light;print-color-adjust:exact}}\n")
        for old, new in aa._TERM_REMAP:
            self.assertIn(f'[style*="--aa-c:{old}"]{{--aa-c:var({aa._TERM_TONES[new]})!important}}', aa._TERM_CSS)
            self.assertIn(f'[style*="color:{old}"]{{color:var({aa._TERM_TONES[new]})!important}}', aa._TERM_CSS)
        # Outside the palettes and the remapped selectors no rule names a colour of its own.
        rest = re.sub(r'\[style\*="[^"]*"\]', "", css.replace(pairs, "").replace(screen, ""))
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", rest), [])

    def test_theme_names_the_ground(self):
        plain = aa.figure_html(term())
        self.assertTrue(plain.startswith('<figure class="aa-term"><style>'))
        self.assertNotIn("theme", aa.validate_figure(term(theme=""))["data"])
        self.assertEqual(aa.figure_html(term(theme="auto")), plain)
        for theme in aa._TERM_PALETTES:
            with self.subTest(theme=theme):
                spec = aa.validate_figure(term(theme=theme))
                assert_figure_round_trip(spec)
                self.assertEqual(aa.parse_figure(aa.figure_toon(spec), input_format="toon"), spec)
                fragment = aa.figure_html(spec)
                self.assertEqual(fragment, plain.replace('class="aa-term"', f'class="aa-term aa-term-{theme}"'))
                self.assertIsNone(MOTION.search(fragment))
                # The reader's own terminal gives the ground, so the text and ANSI twins do not change.
                self.assertEqual(aa.figure_text(spec, color=True), aa.figure_text(term(), color=True))
        for outer in (aa.make_figure("frames", title="4", frames=[{"label": "a", "terminal": {"theme": "blue"}},
                                                              {"label": "b", "terminal": {}}]),
                      aa.make_figure("bento", title="b", layout="hub", center={"terminal": {"theme": "blue"}},
                                     cards=[{"id": "a", "label": "A"}, {"id": "b", "label": "B"}])):
            self.assertIn('<figure class="aa-term aa-term-blue">', aa.figure_html(outer))

    def test_sequence_badges_inside_terminal_meet_contrast(self):
        """Effective colours in every theme: the badge fill after the remap, and the badge text the terminal overrides."""
        tones = list(aa._TERM_TONES)
        sequence = {"actors": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                    "messages": [{"from": "a", "to": "b", "label": t, "tone": t} for t in tones]}
        fragment = aa.figure_html(term(body={"sequence": sequence}))
        rule = re.search(r"(?<!screen )\.aa-seq-msg b\{([^}]*)\}", fragment).group(1)
        self.assertIn("background:var(--aa-c)", rule)
        badge = re.search(r"\.aa-term-screen \.aa-seq-msg b\{color:var\((--[\w-]+)\)\}", fragment).group(1)
        remap = dict(aa._TERM_REMAP)
        for number, tone in enumerate(tones, 1):
            shared = aa._BOARD_SOLID[tone]
            fill = re.search(rf'data-seq-message="{number}" style="[^"]*--aa-c:([^;"]+)', fragment)
            self.assertIsNotNone(fill, tone)
            self.assertEqual(fill.group(1), shared)
            if shared.startswith("var("):
                name = shared[4:].split(",")[0].strip()    # a page variable takes the value the window sets for it
            else:
                name = aa._TERM_TONES[remap[shared]]
                self.assertIn(f'[style*="--aa-c:{shared}"]{{--aa-c:var({name})!important}}', fragment)
            for theme, colours in aa._TERM_PALETTES.items():
                with self.subTest(theme=theme, tone=tone):
                    self.assertGreaterEqual(contrast(colours[badge], colours[name]), 4.5)

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        assert_figure_round_trip(spec)
        template = aa.figure_html(aa.figure_template("terminal"))
        self.assertIn('<code>echo ok</code></p><ol class="aa-term-log"', template)
        self.assertIn('<b style="--aa-c:var(--ui-muted)">shell</b>', template)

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
                      'style="--aa-c:var(--aa-danger)">●</span>L0</li>', fragment)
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
        self.assertIn('<span aria-hidden="true" style="--aa-c:var(--aa-info)">&lt;</span>', fragment)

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
            "top field": {"tint": "light"},
            "theme": {"theme": "sepia"},
            "theme list": {"theme": ["dark"]},
            "blink": {"cursor": "blink"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(term(**data))


if __name__ == "__main__":
    unittest.main()
