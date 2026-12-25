"""bento layout hub: one centre figure surrounded by numbered cards, DOM order centre then cards."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
TERMINAL = {"terminal": {"title": "~/studio", "command": "agent run"}}


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "toolchain-hub-bento.toon").read_bytes(), input_format="toon")


def hub(cards=None, **data):
    base = {"title": "囲み", "layout": "hub", "center": TERMINAL,
            "cards": cards if cards is not None else [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "bento", "data": base}


class BentoHubTests(unittest.TestCase):
    def test_fixture_renders_centre_then_cards(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-hub"><style>' + aa._HUB_CSS + aa._BENTO_HOST_CSS + '</style><figcaption>'
                                            '道具カードが端末を囲む（投稿の配置を再構成）</figcaption><div class="aa-hub-grid">'
                                            '<div class="aa-hub-center" style="--r:2;--rs:2"><figure class="aa-term">'))
        self.assertIn('</figure></div><ul class="aa-hub-cards" role="list"><li class="aa-hub-card" data-bento-card="rea" '
                      'style="--aa-c:var(--ui-accent,#9165c4);--r:1;--c:2"><span class="aa-hub-num">01</span><strong>REA</strong>'
                      '<span class="aa-hub-done"><span aria-hidden="true">✓</span><span class="aa-hub-sr">完了</span></span>'
                      '<small class="aa-hub-tag">CORE</small></li>', fragment)
        self.assertIn('data-bento-card="jadx" style="--aa-c:#617083;--r:2;--c:3"><span class="aa-hub-num">05</span>'
                      '<strong>jadx</strong><small class="aa-hub-tag">MOBILE &amp; APPS</small></li>', fragment)
        self.assertEqual(re.findall(r'data-bento-card="([^"]+)"', fragment),
                         ["rea", "ghidra", "ghidramcp", "jadx", "frida", "angr"])
        self.assertTrue(fragment.endswith('<small class="aa-hub-tag">BINARY</small></li></ul></div></figure>'))
        self.assertEqual(fragment.count(" data-hub-same-title"), 0)
        self.assertIsNone(MOTION.search(fragment))

    def test_places(self):
        cases = {
            2: ([(1, 1), (1, 3)], 1, 1),
            3: ([(1, 1), (2, 1), (1, 3)], 1, 2),
            4: ([(1, 2), (2, 1), (2, 3), (3, 2)], 2, 1),
            6: ([(1, 2), (2, 1), (3, 1), (2, 3), (3, 3), (4, 2)], 2, 2),
            8: ([(1, 1), (1, 3), (2, 1), (3, 1), (2, 3), (3, 3), (4, 1), (4, 3)], 2, 2),
        }
        for count, expected in cases.items():
            with self.subTest(count=count):
                self.assertEqual(aa._hub_places(count), expected)
        places, start, span = aa._hub_places(24)
        self.assertEqual((start, span, len(places), len(set(places))), (2, 9, 24, 24))
        self.assertEqual(places[:3], [(1, 1), (1, 2), (1, 3)])
        self.assertEqual(places[-3:], [(11, 1), (11, 2), (11, 3)])

    def test_centres(self):
        strip = {"diagram": {"layout": "strip", "nodes": [{"id": "a", "label": "a"}], "rows": [["a"]]}}
        fragment = aa.figure_html(hub(center=strip))
        self.assertTrue(fragment.startswith('<figure class="aa-hub"><style>' + aa._HUB_CSS + aa._BENTO_HOST_CSS + aa._STRIP_CSS + '</style>'))
        self.assertIn('<div class="aa-hub-center" data-hub-same-title style="--r:1;--rs:1"><div class="aa-strip-box">', fragment)
        mock = aa.figure_html(hub(center={"ui-mock": {"parts": [{"kind": "text", "text": "中"}]}}))
        self.assertIn(aa._HUB_CSS + aa._BENTO_HOST_CSS + aa._MOCK_CSS + '</style>', mock)
        self.assertIn('style="--r:1;--rs:1"><figure class="aa-mock aa-mock-window" role="img" aria-label="囲み／中">', mock)
        tree = aa.figure_html(hub(center={"tree": {"title": "別", "nodes": [{"label": "root"}]}}))
        self.assertIn('<div class="aa-hub-center" style="--r:1;--rs:1"><figure class="aa-tree">', tree)

    def test_defaults_links_and_empty_cells(self):
        cards = [{"id": "a", "label": "A", "number": "", "tag": "", "tone": "", "done": "", "href": ""},
                 {"id": "b", "label": "B", "href": "https://example.com/b?x=1&y=2"}]
        data = aa.validate_figure(hub(cards))["data"]
        self.assertEqual(data["cards"][0], {"id": "a", "label": "A", "number": "", "tag": "", "tone": "neutral", "done": False})
        self.assertEqual(data["layout"], "hub")
        fragment = aa.figure_html(hub(cards))
        self.assertIn('style="--aa-c:#617083;--r:1;--c:1"><strong>A</strong></li>', fragment)
        self.assertIn('<strong><a href="https://example.com/b?x=1&amp;y=2">B</a></strong>', fragment)
        grid = aa.validate_figure({"schema": aa.FIGURE_SCHEMA, "kind": "bento",
                                   "data": {"title": "t", "layout": "grid", "cards": [{"id": "a", "label": "A"}]}})
        self.assertNotIn("layout", grid["data"])
        self.assertEqual(grid, aa.validate_figure({"schema": aa.FIGURE_SCHEMA, "kind": "bento", "data": {
            "title": "t", "layout": "", "cards": [{"id": "a", "label": "A"}]}}))

    def test_round_trip_and_idempotence(self):
        spec = fixture_spec()
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(spec))
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)

    def test_limits(self):
        cards = [{"id": str(i), "number": "１２３", "label": "x" * 120, "tag": "t" * 40, "done": True} for i in range(24)]
        fragment = aa.figure_html(hub(cards))
        self.assertEqual(fragment.count('<li class="aa-hub-card"'), 24)
        self.assertIn('style="--r:2;--rs:9"', fragment)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        cards = [{"id": bad + '"', "label": bad, "tag": bad, "number": "<b>"}, {"id": "b", "label": "B"}]
        fragment = aa.figure_html(hub(cards, title=bad))
        self.assertNotIn("<img", fragment)
        self.assertNotIn('"aa-hub-num"><b>', fragment)
        self.assertIn('data-bento-card="&lt;img src=x onerror=alert(1)&gt;&quot;"', fragment)
        self.assertIn('<span class="aa-hub-num">&lt;b&gt;</span>', fragment)

    def test_invalid_hubs_are_rejected(self):
        card = {"id": "a", "label": "A"}
        two = [card, {"id": "b", "label": "B"}]
        cases = {
            "1 card": {"cards": [card]},
            "25 cards": {"cards": [dict(card, id=str(i)) for i in range(25)]},
            "cards text": {"cards": "a"},
            "duplicate id": {"cards": [card, card]},
            "no center": {"center": None},
            "center hub": {"center": {"bento": {"layout": "hub", "center": TERMINAL, "cards": two}}},
            "center card-board": {"center": {"card-board": aa.figure_template("card-board")["data"]}},
            "center panel": {"center": {"panel": aa.figure_template("panel")["data"]}},
            "center frames": {"center": {"frames": aa.figure_template("frames")["data"]}},
            "center two": {"center": dict(TERMINAL, tree={"nodes": [{"label": "r"}]})},
            "center text": {"center": {"terminal": "x"}},
            "center layered": {"center": {"diagram": {"nodes": ["a"], "edges": []}}},
            "center bad": {"center": {"tree": {"nodes": []}}},
            "http href": {"cards": [dict(card, href="http://example.com"), two[1]]},
            "javascript href": {"cards": [dict(card, href="javascript:alert(1)"), two[1]]},
            "number 4": {"cards": [dict(card, number="0001"), two[1]]},
            "number int": {"cards": [dict(card, number=12), two[1]]},
            "done text": {"cards": [dict(card, done="true"), two[1]]},
            "bad tone": {"cards": [dict(card, tone="pink"), two[1]]},
            "grid fields": {"cards": [dict(card, col_span=2), two[1]]},
            "body": {"cards": [dict(card, body={"bits": {}}), two[1]]},
            "columns": {"columns": 3},
            "narrow": {"narrow": {"columns": 1}},
            "bad layout": {"layout": "ring"},
            "center on grid": {"layout": "grid"},
            "hub fields on grid": {"layout": "grid", "center": None, "cards": [dict(card, number="01")]},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                spec = hub(**data)
                if spec["data"]["center"] is None:
                    del spec["data"]["center"]
                with self.assertRaises(ValueError):
                    aa.validate_figure(spec)

    def test_hub_is_not_its_own_kind(self):
        self.assertNotIn("hub", aa.FIGURE_KINDS)
        self.assertIn("bento", aa._FRAME_BODIES)


if __name__ == "__main__":
    unittest.main()
