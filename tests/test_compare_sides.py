"""compare figure: exactly two sides, each a label, an optional body and a verdict."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
STRIP = {"layout": "strip", "nodes": [{"id": "n", "label": "N", "shape": "chip"}], "rows": [["n"]]}


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "drawn-vs-picked-compare.toon").read_bytes(), input_format="toon")


def compare(**data):
    base = {"title": "比較", "sides": [{"label": "TCP"}, {"label": "UDP", "tone": ""}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "compare", "data": base}


class CompareTests(unittest.TestCase):
    def test_fixture_renders_two_sides_with_text_and_icons(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-compare"><style>'))
        self.assertIn("grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr))", fragment)
        self.assertIn('<div class="aa-compare-side" style="--aa-c:#c44747"><strong class="aa-compare-label">'
                      'AIに描かせた時</strong><p class="aa-compare-text">1枚ごとに顔・線の太さ・色がばらばらになる。</p>'
                      '<span class="aa-compare-verdict">× 絵柄がそろわない</span></div>', fragment)
        self.assertIn('<div class="aa-compare-side" style="--aa-c:#27865e"><strong class="aa-compare-label">'
                      '素材サイトから選ばせた時</strong><div class="aa-compare-body" data-compare-same-title>'
                      '<figure class="aa-icons">', fragment)
        self.assertIn('aria-label="素材サイトから選ばせた時：3枚（3/3）"', fragment)
        self.assertTrue(fragment.endswith("</div></div><p>説明用の例で、計測値ではない。</p></figure>"))
        self.assertNotIn(aa._STRIP_CSS, fragment)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("compare"))
        self.assertEqual(template.count('<p class="aa-compare-text">Text</p>'), 2)
        self.assertIsNone(MOTION.search(template))

    def test_bare_sides_strip_and_figure_bodies(self):
        bare = aa.figure_html(compare())
        self.assertIn('<div class="aa-compare-side" style="--aa-c:#617083"><strong class="aa-compare-label">TCP</strong></div>',
                      bare)
        self.assertNotIn('<span class="aa-compare-verdict">', bare)
        self.assertTrue(bare.endswith("</div></div></figure>"))
        bits = {"rows": [{"cells": [{"text": "1"}]}]}
        rich = aa.figure_html(compare(sides=[{"label": "左", "verdict": "", "body": {"diagram": STRIP}},
                                             {"label": "右", "body": {"bits": dict(bits, title="ビット")}}]))
        self.assertIn('<strong class="aa-compare-label">左</strong><div class="aa-strip-box">', rich)
        self.assertEqual(rich.count(aa._STRIP_EXTRA_CSS), 1)
        self.assertIn('<div class="aa-compare-body"><figure class="aa-bits"><style>', rich)
        self.assertIn("<figcaption>ビット</figcaption>", rich)
        self.assertEqual(rich.count("<style>"), 2)
        self.assertIsNone(MOTION.search(rich))

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(compare(title=bad, caption=bad, sides=[
            {"label": bad, "verdict": bad, "body": {"text": bad}}, {"label": "B"}]))
        self.assertNotIn("<img", fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 5)

    def test_invalid_comparisons_are_rejected(self):
        side = {"label": "A"}
        cases = {
            "one side": {"sides": [side]},
            "three sides": {"sides": [side] * 3},
            "sides type": {"sides": {}},
            "tone": {"sides": [dict(side, tone="pink"), side]},
            "side field": {"sides": [dict(side, color="red"), side]},
            "body type": {"sides": [dict(side, body=[]), side]},
            "two bodies": {"sides": [dict(side, body={"text": "a", "bits": {}}), side]},
            "nested compare": {"sides": [dict(side, body={"compare": {}}), side]},
            "nested panel": {"sides": [dict(side, body={"panel": {}}), side]},
            "card-board body": {"sides": [dict(side, body={"card-board": {}}), side]},
            "body value type": {"sides": [dict(side, body={"bits": []}), side]},
            "bad figure body": {"sides": [dict(side, body={"icon-array": {"icon": "x", "total": 0}}), side]},
            "empty text": {"sides": [dict(side, body={"text": " "}), side]},
            "long text": {"sides": [dict(side, body={"text": "x" * 401}), side]},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(compare(**data))


if __name__ == "__main__":
    unittest.main()
