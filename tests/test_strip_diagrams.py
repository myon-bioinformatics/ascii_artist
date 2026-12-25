"""Strip diagram layout: explicit stages, static markup, unchanged existing output."""
import copy, hashlib, json, unittest
from html.parser import HTMLParser
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
FENCE = "\x60" * 3

# figure_html / flow_html output digests taken at the commit before layout "strip".
EXISTING_OUTPUT_SHA256 = {
    "batch-comparison.toon": "e1cca4168c4fa75e09e58ff3c314ae588f52b5ddfaa310dd11349d73dae036f1",
    "branch-diagram.toon": "dc5a1f7dedf655498ecbe71556bda2eda24e4a72b8edc760e5eac0642cc442c3",
    "compact-roles.toon": "05e92a2f3b3654a8d7ebd530e4f7e20c278a291378b2e89bed43e3f76fdcdc35",
    "evidence-reuse.toon": "b9154b5414de638be16b8c7eae47af496c3fc648abf43ed4a9140102ee2540cc",
    "figure-binary-layout.toon": "bada740b6180b5d72f3ef095130f31dbdc909f04d76965bfe490d49397e31e12",
    "figure-checklist.toon": "d07ad5f77b1116405dffea3b4ccd7b9501e9739835dcc1257c37c36cf68257e1",
    "figure-ci-comparison.toon": "e19c21d2d238e63262044cfc39de5b9932c228925b12e0250fbc3645f56812ad",
    "figure-ci-pytest-path.toon": "6e3cae25fe4fb7616dcb33f2105711f457a4ba33b3fd0f8f23a5518db8f3b9cd",
    "figure-ci-recovery.toon": "43d3b6615bb36d69aa6885cdf1f18747255cff5fdc588cdef51df05254cc5dd4",
    "figure-ci-responsibility.toon": "2424eb2423e9031e48f2ff0659ffdde8295d51b0d7d7d3b478f279a811ffb781",
    "flow:pr-flow.toon": "d5d28600270288a9eb10828f7941bd8c88f261628d4a5b4097c5cde72c4fadc3",
    "flow:responsibility-flow.toon": "c703aad127e76ae164333379924db70643c5adfcc9802e3aca86d152b69e94ce",
    "grouped-diagram.toon": "06a359bae4dad8cd027a96d0814b4b883f229883c1590ecce992a5c6bab0cabb",
    "handoff-lines.toon": "2a847a1b017b79827422c53b590474bbad2ccf1f857e241abe87600a528536a6",
    "lifecycle-diagram.toon": "26b16d18acf632f06d850940d8b43eed8336a4070f08bb556ab237576771ed78",
    "mutation-comparison.toon": "2d0018105b1cdf10df2d389c6d4cb765bc2e72cf2cbb3c2f33850ec72a7df2a0",
    "parallel-lanes.toon": "3cf1785ca381b37dbe86ebcaa40f4c5b4ebe6fa83f01220f4af627cafe2957c1",
    "snapshot-transfer.toon": "d1c1afe76fd4289214ddd9ff986c7e3e6eebca65146230b2a8f7b0be33fca960",
    "template:axis": "2bfd22775174d75e07e0b426f50891dece21c0b955a1092accd1f1818deecb33",
    "template:checklist": "1afe0cc072c4d793637d785a104746b915b4d526a568a9c91a8a66f98ef821b2",
    "template:diagram": "c7fd4696ddc0e19915aac5fff5e9e5670468fe49ac5174b5ca793256e94fe854",
    "template:flow": "98a983b2a8f0b93aa90cb61874ba0f13906460f2c380ad1d9eb67c323d814778",
    "template:grid": "6d84af1cc0e86038c41a8090849f13e4da20283b6820591b73e059a91981b8af",
    "template:panel": "3482fbb0b13ae056069a693b85e806cbbf0f06a10c70527c4144ade8f9838c4a",
    "template:set-relation": "fe5628b9cea3d9a386c28a4358dce4d10babc82066571d5e23fd56a75a4b52c3",
}


def pattern_strips():
    """The 12 strip diagrams of the agent-pattern board fixture, titled by card."""
    board = aa._toon_codec().loads((FIXTURES / "agent-pattern-board.toon").read_text(encoding="utf-8"), strict=True)["data"]
    return [(card["id"], aa.make_figure("diagram", title=card["title"], **card["diagram"]))
            for card in board["cards"]]


def strip(**data):
    base = {"title": "流れ", "layout": "strip",
            "nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
            "rows": [["a"], ["b"]], "edges": [{"source": "a", "target": "b"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "diagram", "data": base}


class Tags(HTMLParser):
    def __init__(self, fragment):
        super().__init__()
        self.tags = []
        self.feed(fragment)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class StripDiagramTests(unittest.TestCase):
    def test_existing_fixture_and_template_output_is_byte_identical(self):
        actual = {}
        for name in sorted(EXISTING_OUTPUT_SHA256):
            if name.startswith("template:"):
                fragment = aa.figure_html(aa.figure_template(name.split(":", 1)[1]))
            elif name.startswith("flow:"):
                spec = aa._toon_codec().loads((FIXTURES / name.split(":", 1)[1]).read_text(encoding="utf-8"), strict=True)
                fragment = aa.flow_html(spec)
            else:
                fragment = aa.figure_html(aa.parse_figure((FIXTURES / name).read_bytes(), input_format="toon"))
            actual[name] = hashlib.sha256(fragment.encode("utf-8")).hexdigest()
        self.assertEqual(actual, EXISTING_OUTPUT_SHA256)

    def test_twelve_pattern_strips_render_expected_parts(self):
        strips = dict(pattern_strips())
        self.assertEqual(len(strips), 12)
        for identity, spec in strips.items():
            with self.subTest(pattern=identity):
                fragment = aa.figure_html(spec)
                tags = Tags(fragment).tags
                placed = [a["data-strip-node"] for _, a in tags if "data-strip-node" in a]
                self.assertCountEqual(placed, [n["id"] for n in spec["data"]["nodes"]])
                arrows = sum(1 for _, a in tags if a.get("class") == "aa-strip-arrow")
                self.assertEqual(arrows, len(spec["data"]["rows"]) - 1)
                self.assertEqual(fragment.count("<style>"), 1)
        for identity in ("precheck", "hook"):
            self.assertIn("aa-strip-node aa-strip-decision", aa.figure_html(strips[identity]))
        blind = aa.figure_html(strips["blind"])
        self.assertIn("aa-strip-node aa-strip-barrier", blind)
        self.assertIn("監視A<small>OK</small>", blind)
        compact = aa.figure_html(strips["compact"])
        self.assertEqual(compact.count('role="meter"'), 4)
        self.assertIn('aria-valuenow="99" aria-valuemin="0" aria-valuemax="100" '
                      'aria-label="使用量 [c] 99%"', compact)
        self.assertIn('<i style="width:23%"></i>', compact)
        self.assertIn("<small>圧縮</small>", compact)
        self.assertIn('<li data-strip-rail="return">↺ 再試行 · 上限 2回</li>',
                      aa.figure_html(strips["bounded"]))
        self.assertIn('<li data-strip-rail="skip">↷ 確認不要なものは直接</li>',
                      aa.figure_html(strips["gate"]))
        self.assertIn('<li data-strip-rail="return">↺ 次の実行へ</li>',
                      aa.figure_html(strips["feedback"]))
        precheck = aa.figure_html(strips["precheck"])
        # One arrow per stage gap; the first labelled edge is shown, all edges are named.
        self.assertIn("<small>通す</small>", precheck)
        self.assertNotIn("<small>止める</small>", precheck)
        self.assertIn('aria-label="事前判定：依頼 → 判定（依頼）、判定 → 本処理（通す）、判定 → 却下（止める）"',
                      precheck)
        worktree = strips["worktree"]["data"]
        self.assertEqual(worktree["edges"], [])
        self.assertEqual([n["value"] for n in worktree["nodes"]], [70, 40])

    def test_empty_toon_cells_mean_unspecified_and_normalize_away(self):
        spec = dict(pattern_strips())["bounded"]["data"]
        self.assertEqual(spec["edges"][0], {"source": "r", "target": "f", "label": ""})
        self.assertEqual(spec["edges"][2]["limit"], 2)
        figure = strip(nodes=[{"id": "a", "label": "A", "tone": "", "shape": "", "value": ""},
                              {"id": "b", "label": "B"}],
                       edges=[{"source": "a", "target": "b", "style": "", "tone": "",
                               "return": "", "skip": "", "limit": ""}])
        data = aa.validate_figure(figure)["data"]
        self.assertEqual(data["nodes"][0]["tone"], "neutral")
        self.assertNotIn("shape", data["nodes"][0])
        self.assertEqual(data["edges"], [{"source": "a", "target": "b", "label": ""}])

    def test_round_trip_through_markdown_fence_and_json(self):
        for identity, spec in pattern_strips():
            with self.subTest(pattern=identity):
                page = aa.figure_html(spec)
                body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
                self.assertEqual(aa.parse_figure_json(body), spec)
                self.assertEqual(aa.figure_fence_html(body), page)
                self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)

    def test_edge_style_tone_rails_and_caption(self):
        figure = strip(
            nodes=[{"id": "a", "label": "同じ"}, {"id": "b", "label": "同じ"},
                   {"id": "c", "label": "C", "icon": "⚙", "note": "補足"}],
            rows=[["a"], ["b"], ["c"]],
            edges=[{"source": "a", "target": "b", "style": "dashed", "tone": "danger"},
                   {"source": "b", "target": "c", "style": "solid", "tone": "neutral"},
                   {"source": "c", "target": "c", "return": True, "style": "solid", "tone": "info"},
                   {"source": "a", "target": "c", "skip": True}],
            caption="説明")
        fragment = aa.figure_html(figure)
        self.assertIn('<span class="aa-strip-arrow" aria-hidden="true" data-strip-style="dashed" '
                      'style="color:#c44747"></span>', fragment)
        self.assertIn('<span class="aa-strip-arrow" aria-hidden="true" data-strip-style="solid"></span>',
                      fragment)
        self.assertIn('<li data-strip-rail="return" data-strip-style="solid" style="color:#318ca8">'
                      '↺ C → C</li>', fragment)
        self.assertIn('<li data-strip-rail="skip">↷ 同じ [a] → C</li>', fragment)
        self.assertIn("⚙ C<small>補足</small>", fragment)
        self.assertIn("<p>説明</p></figure>", fragment)
        self.assertIn('aria-label="流れ：同じ [a] → 同じ [b]、', fragment)
        lone = aa.figure_html(strip(nodes=[{"id": "a", "label": "A"}], rows=[["a"]], edges=[]))
        self.assertIn('aria-label="流れ"', lone)
        self.assertNotIn("aa-strip-rails\"", lone)
        gap = aa.figure_html(strip(nodes=[{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                                   rows=[["a"], ["b"]], edges=[]))
        self.assertIn('<span class="aa-strip-arrow" aria-hidden="true"></span>', gap)

    def test_invalid_strip_inputs_are_rejected(self):
        meter = {"id": "a", "label": "A", "shape": "meter", "value": 50}
        cases = {
            "shape on cards": {"layout": "cards", "nodes": [{"id": "a", "label": "A", "shape": "meter"}],
                               "rows": [["a"]], "edges": []},
            "return on cards": {"layout": "cards", "nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                                "rows": [["a"], ["b"]], "edges": [{"source": "a", "target": "b", "return": True}]},
            "connections on strip": {"connections": "lines"},
            "groups on strip": {"nodes": [{"id": "a", "label": "A", "rows": [["b"]]}, {"id": "b", "label": "B"}]},
            "missing rows": {"rows": None},
            "unknown shape": {"nodes": [{"id": "a", "label": "A", "shape": "star"}, {"id": "b", "label": "B"}]},
            "meter without value": {"nodes": [{"id": "a", "label": "A", "shape": "meter"}, {"id": "b", "label": "B"}]},
            "meter value 101": {"nodes": [dict(meter, value=101), {"id": "b", "label": "B"}]},
            "meter value bool": {"nodes": [dict(meter, value=True), {"id": "b", "label": "B"}]},
            "value without meter": {"nodes": [{"id": "a", "label": "A", "value": 3}, {"id": "b", "label": "B"}]},
            "tone": {"nodes": [{"id": "a", "label": "A", "tone": "pink"}, {"id": "b", "label": "B"}]},
            "backward without return": {"rows": [["b"], ["a"]]},
            "same stage without return": {"rows": [["a", "b"]]},
            "forward return": {"edges": [{"source": "a", "target": "b", "return": True}]},
            "skip to next stage": {"edges": [{"source": "a", "target": "b", "skip": True}]},
            "return and skip": {"edges": [{"source": "b", "target": "a", "return": True, "skip": True}]},
            "return not bool": {"edges": [{"source": "b", "target": "a", "return": "yes"}]},
            "limit without return": {"edges": [{"source": "a", "target": "b", "limit": 2}]},
            "limit 100": {"edges": [{"source": "b", "target": "a", "return": True, "limit": 100}]},
            "limit 0": {"edges": [{"source": "b", "target": "a", "return": True, "limit": 0}]},
            "edge style": {"edges": [{"source": "a", "target": "b", "style": "dotted"}]},
            "edge tone": {"edges": [{"source": "a", "target": "b", "tone": "pink"}]},
            "edge field": {"edges": [{"source": "a", "target": "b", "weight": 1}]},
            "duplicate edge": {"edges": [{"source": "a", "target": "b"}, {"source": "a", "target": "b"}]},
            "unknown endpoint": {"edges": [{"source": "a", "target": "z"}]},
            "unknown return endpoint": {"edges": [{"source": "a", "target": "b"},
                                                  {"source": "b", "target": "z", "return": True}]},
            "duplicate id": {"nodes": [{"id": "a", "label": "A"}, {"id": "a", "label": "B"}]},
            "no nodes": {"nodes": []},
            "edges not list": {"edges": {}},
            "empty rows": {"rows": []},
            "empty row": {"rows": [["a"], [], ["b"]]},
            "unknown row id": {"rows": [["a"], ["b", "z"]]},
            "placed twice": {"rows": [["a"], ["b", "a"]]},
            "not placed": {"rows": [["a"]], "edges": []},
            "empty title": {"title": " "},
            "caption type": {"caption": 3},
        }
        for name, change in cases.items():
            with self.subTest(case=name), self.assertRaises(ValueError):
                aa.figure_html(strip(**change))

    def test_static_markup_and_escaping(self):
        hostile = '<img src=x onerror=alert(1)>'
        figure = strip(title=hostile, caption=hostile,
                       nodes=[{"id": "a", "label": hostile, "note": hostile, "icon": "<b>"},
                              {"id": "b", "label": "B", "shape": "meter", "value": 9}],
                       edges=[{"source": "a", "target": "b", "label": hostile},
                              {"source": "b", "target": "a", "label": hostile, "return": True}])
        fragments = [aa.figure_html(figure)] + [aa.figure_html(s) for _, s in pattern_strips()]
        for fragment in fragments:
            for forbidden in ("<script", "@keyframes", "animation", "transition", "image/gif", "<progress"):
                self.assertNotIn(forbidden, fragment)
        self.assertNotIn("<img", fragments[0])
        self.assertNotIn("<b>", fragments[0])
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", fragments[0])


if __name__ == "__main__":
    unittest.main()
