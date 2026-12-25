"""Strip extras: meter threshold/display, chip, active/chosen, boxes and in-node items."""
import copy, hashlib, json, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
FENCE = "\x60" * 3

# figure_html digests of the 12 pattern strips and both card-board layouts, taken at the
# commit before these fields existed: a strip that does not use them keeps its bytes.
BASELINE_SHA256 = {
    "board:grid": "b12ced4340a38e273730196786639ae2c6893341d9e6d8980067813068835123",
    "board:rows": "86103f528db59e17cfa58dfee8a096f27a2979f77d64f910a19fec9b46d0a1d4",
    "strip:blind": "c20fd044095e1c68ad47257d542a2a9666291cd1bc2727fe5c9d17490ebf8cf7",
    "strip:bounded": "e1a54ab8bd29b8cbf02bf1f2464b4a66585d169d170c457148dfc0f8be653abb",
    "strip:compact": "aa8272262f7486cab0a0ea37f292447470016b049e29a129198a58df0757be8e",
    "strip:feedback": "25458074262336a6a2ff7f66014797d8e34776ad4ab2cf65313d4bcde1c6d764",
    "strip:gate": "8145799ca9c687ecdceef49c3a1fffc23b1318e63be4da566596b94de7ef42eb",
    "strip:hook": "be22e6f5f11db348160a43fc37999e95186ef3165166d8eb29947bb182572988",
    "strip:parallel": "3c1afdec78883d7608cf9c61dadb3f8c1c097f8d7bc100b4afd5d3bffcb43c97",
    "strip:pipeline": "6bbf4ee81166fcaf0b1c584d01f840a01112b4799062d1136e390219d1cd49b9",
    "strip:precheck": "1ba0a0ebb17fad03101752c21fbd9db9f8317b4d2c2455776ff5ed6ca90cfe07",
    "strip:single": "1c75f60b606434ef4478d1e85e4d53566ae482ff030d1cc5a7d8cadb32e7165a",
    "strip:split": "917a3f16dc3647f2f7227ce530c5f2f0cf597dec770d22342ce10a44c16a0347",
    "strip:worktree": "62ab3dc833784c2edf99165200cb34a34401a791da2271201c233a7410d20d3d",
}


def extras_spec():
    return aa.parse_figure((FIXTURES / "strip-extras.toon").read_bytes(), input_format="toon")


def strip(**data):
    base = {"title": "流れ", "layout": "strip",
            "nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
            "rows": [["a"], ["b"]], "edges": [{"source": "a", "target": "b"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": base}


def with_node(**fields):
    return strip(nodes=[dict({"id": "a", "label": "A"}, **fields), {"id": "b", "label": "B"}])


class StripExtrasTests(unittest.TestCase):
    def test_strips_without_extras_keep_their_bytes(self):
        raw = aa._toon_codec().loads((FIXTURES / "agent-pattern-board.toon").read_text(encoding="utf-8"), strict=True)
        actual = {"strip:" + c["id"]: hashlib.sha256(aa.figure_html(
            aa.make_figure("diagram", title=c["title"], **c["diagram"])).encode()).hexdigest()
            for c in raw["data"]["cards"]}
        actual["board:grid"] = hashlib.sha256(aa.figure_html(aa.validate_figure(raw)).encode()).hexdigest()
        raw["data"]["layout"] = "rows"
        raw["data"].pop("columns", None)
        actual["board:rows"] = hashlib.sha256(aa.figure_html(aa.validate_figure(raw)).encode()).hexdigest()
        self.assertEqual(actual, BASELINE_SHA256)
        self.assertNotIn("aa-strip-tick", aa.figure_html(aa.validate_figure(raw)))

    def test_chip_without_other_extras_has_its_css(self):
        fragment = aa.figure_html(with_node(shape="chip"))
        self.assertIn('aa-strip-node aa-strip-chip', fragment)
        self.assertIn('.aa-strip-chip{', fragment)

    def test_fixture_renders_every_extra(self):
        spec = extras_spec()
        fragment = aa.figure_html(spec)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIn(".aa-strip-group{", fragment)
        self.assertIn('<div class="aa-strip-node aa-strip-meter" data-strip-node="f" style="--aa-c:#b87c2d" '
                      'role="meter" aria-valuenow="64" aria-valuemin="0" aria-valuemax="100" '
                      'aria-valuetext="0.64 split" aria-label="どのファイル 0.64 split（しきい値 75%）">'
                      '<span>どのファイル 0.64 split</span><span class="aa-strip-bar"><i style="width:64%"></i>'
                      '<b class="aa-strip-tick" style="left:75%"></b></span></div>', fragment)
        self.assertIn("0.81 sharp", fragment)
        self.assertEqual(fragment.count('class="aa-strip-tick"'), 2)
        self.assertIn('aa-strip-node aa-strip-chip aa-strip-active" data-strip-node="s" data-strip-active=""', fragment)
        self.assertIn('<span aria-hidden="true">▶ </span>Sonnet<span class="aa-strip-sr">（いま動作中）</span>', fragment)
        self.assertIn('aa-strip-node aa-strip-chosen" data-strip-node="r" data-strip-chosen=""', fragment)
        self.assertIn('<span aria-hidden="true">✓ </span>結果<span class="aa-strip-sr">（選択）</span>', fragment)
        self.assertIn('<div class="aa-strip-group" role="group" aria-label="探索" style="--aa-c:#318ca8">'
                      '<span class="aa-strip-group-label">探索</span>', fragment)
        # Boxed chips stay in stage order inside one frame; the unboxed node stays outside it.
        group = fragment.split('<div class="aa-strip-group"', 1)[1].split("</div></div>", 1)[0]
        self.assertEqual([k for k in ("h1", "h2", "h3", "s") if f'data-strip-node="{k}"' in group],
                         ["h1", "h2", "h3"])
        self.assertIn('<ul class="aa-strip-items"><li>方針を決める前</li><li>同じエラーが2回</li>'
                      '<li>完了を宣言する前</li></ul>', fragment)
        data = spec["data"]
        self.assertEqual(data["boxes"], [{"label": "探索", "tone": "info", "members": ["h1", "h2", "h3"]}])
        self.assertEqual(data["nodes"][5]["threshold"], 75)
        for forbidden in ("<script", "@keyframes", "animation", "transition", "image/gif", "<progress"):
            self.assertNotIn(forbidden, fragment)

    def test_meter_without_display_or_threshold_and_box_order(self):
        plain = aa.figure_html(strip(nodes=[{"id": "a", "label": "A", "shape": "meter", "value": 5,
                                             "threshold": "", "display": ""}, {"id": "b", "label": "B"}]))
        self.assertIn('aria-valuemax="100" aria-label="A 5%"><span>A 5%</span>', plain)
        self.assertNotIn("aria-valuetext", plain)
        self.assertNotIn("<b ", plain)
        threshold_only = aa.figure_html(strip(nodes=[
            {"id": "a", "label": "A", "shape": "meter", "value": 0, "threshold": 0}, {"id": "b", "label": "B"}]))
        self.assertIn('aria-label="A 0%（しきい値 0%）"', threshold_only)
        self.assertIn('style="left:0%"', threshold_only)
        # A frame sits where its first member is; members follow stage order, not list order.
        figure = strip(nodes=[{"id": "a", "label": "A"}, {"id": "b", "label": "B"}, {"id": "c", "label": "C"},
                              {"id": "d", "label": "D"}], rows=[["a", "b", "c", "d"]], edges=[],
                       boxes=[{"label": "枠", "tone": "", "members": ["d", "b"]}])
        fragment = aa.figure_html(figure)
        at = {k: fragment.index(f'data-strip-node="{k}"') for k in "abcd"}
        label = fragment.index('<span class="aa-strip-group-label">枠</span>')
        self.assertLess(at["a"], label)
        self.assertLess(label, at["b"])
        self.assertLess(at["b"], at["d"])
        self.assertLess(at["d"], at["c"])
        self.assertEqual(fragment.count('class="aa-strip-group"'), 1)
        self.assertIn("--aa-c:var(--ui-border,currentColor)", fragment.split('aa-strip-group"', 1)[1])

    def test_empty_toon_cells_and_round_trip(self):
        figure = strip(nodes=[{"id": "a", "label": "A", "active": "", "chosen": "", "threshold": "",
                               "display": "", "shape": "chip"}, {"id": "b", "label": "B"}])
        node = aa.validate_figure(figure)["data"]["nodes"][0]
        self.assertEqual(node["shape"], "chip")
        for key in ("active", "chosen", "threshold", "display", "items"):
            self.assertNotIn(key, node)
        off = aa.validate_figure(with_node(active=False))["data"]["nodes"][0]
        self.assertNotIn("active", off)
        spec = extras_spec()
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(spec))
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)

    def test_inside_card_board_and_escaping(self):
        hostile = "<img src=x onerror=alert(1)>"
        diagram = {"layout": "strip", "nodes": [
            {"id": "a", "label": hostile, "items": [hostile], "active": True},
            {"id": "m", "label": hostile, "shape": "meter", "value": 3, "threshold": 50, "display": hostile}],
            "rows": [["a", "m"]], "boxes": [{"label": hostile, "members": ["a", "m"]}]}
        board = {"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": {
            "title": "盤", "cards": [{"id": "x", "title": "X", "lines": [{"text": "x"}], "diagram": diagram}]}}
        fragment = aa.figure_html(board)
        self.assertIn(".aa-strip-group{", fragment)
        self.assertNotIn("<img", fragment)
        self.assertGreaterEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 6)
        plain = {"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": {
            "title": "盤", "cards": [{"id": "x", "title": "X", "lines": [{"text": "x"}],
                                      "diagram": {"layout": "strip", "nodes": [{"id": "a", "label": "A"}],
                                                  "rows": [["a"]]}}]}}
        self.assertNotIn(".aa-strip-group{", aa.figure_html(plain))

    def test_invalid_extras_are_rejected(self):
        meter = {"id": "a", "label": "A", "shape": "meter", "value": 50}
        pair = {"id": "b", "label": "B"}
        two = {"nodes": [{"id": "a", "label": "A"}, pair], "rows": [["a", "b"]], "edges": []}
        cases = {
            "threshold without meter": strip(nodes=[{"id": "a", "label": "A", "threshold": 5}, pair]),
            "display without meter": strip(nodes=[{"id": "a", "label": "A", "display": "x"}, pair]),
            "threshold 101": strip(nodes=[dict(meter, threshold=101), pair]),
            "threshold -1": strip(nodes=[dict(meter, threshold=-1), pair]),
            "threshold bool": strip(nodes=[dict(meter, threshold=True), pair]),
            "threshold text": strip(nodes=[dict(meter, threshold="75"), pair]),
            "display too long": strip(nodes=[dict(meter, display="x" * 41), pair]),
            "display type": strip(nodes=[dict(meter, display=3), pair]),
            "active text": with_node(active="yes"),
            "chosen number": with_node(chosen=1),
            "active and chosen": with_node(active=True, chosen=True),
            "items on meter": strip(nodes=[dict(meter, items=["x"]), pair]),
            "items empty": with_node(items=[]),
            "items 9": with_node(items=["x"] * 9),
            "items type": with_node(items="x"),
            "item too long": with_node(items=["x" * 81]),
            "item empty": with_node(items=[" "]),
            "boxes empty": strip(boxes=[]),
            "boxes type": strip(boxes={}),
            "boxes 17": strip(boxes=[{"label": "x", "members": ["a"]}] * 17),
            "box field": strip(**two, boxes=[{"label": "x", "members": ["a"], "color": "red"}]),
            "box no members": strip(**two, boxes=[{"label": "x", "members": []}]),
            "box members type": strip(**two, boxes=[{"label": "x", "members": "a"}]),
            "box member 17": strip(**two, boxes=[{"label": "x", "members": ["a"] * 17}]),
            "box unknown node": strip(**two, boxes=[{"label": "x", "members": ["z"]}]),
            "box member type": strip(**two, boxes=[{"label": "x", "members": [1]}]),
            "box other stages": strip(boxes=[{"label": "x", "members": ["a", "b"]}]),
            "node in two boxes": strip(**two, boxes=[{"label": "x", "members": ["a"]},
                                                     {"label": "y", "members": ["a", "b"]}]),
            "box tone": strip(**two, boxes=[{"label": "x", "tone": "pink", "members": ["a"]}]),
            "box label empty": strip(**two, boxes=[{"label": " ", "members": ["a"]}]),
            "box label long": strip(**two, boxes=[{"label": "x" * 61, "members": ["a"]}]),
            "chip shape on cards": {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": {
                "title": "t", "layout": "cards", "nodes": [{"id": "a", "label": "A", "shape": "chip"}],
                "rows": [["a"]], "edges": []}},
            "boxes on cards": {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": {
                "title": "t", "layout": "cards", "nodes": [{"id": "a", "label": "A"}],
                "rows": [["a"]], "edges": [], "boxes": []}},
            "items on cards": {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": {
                "title": "t", "layout": "cards", "nodes": [{"id": "a", "label": "A", "items": ["x"]}],
                "rows": [["a"]], "edges": []}},
        }
        for name, figure in cases.items():
            with self.subTest(case=name), self.assertRaises(ValueError):
                aa.figure_html(figure)


if __name__ == "__main__":
    unittest.main()
