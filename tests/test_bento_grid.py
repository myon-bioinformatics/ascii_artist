"""bento figure: cards of different sizes placed by col_span/row_span and automatic row flow only."""
import re, unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip

ROOT = Path(__file__).resolve().parents[1]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "responsive-bento-grid.toon").read_bytes(), input_format="toon")


def bento(cards=None, **data):
    base = {"title": "格子", "cards": cards if cards is not None else [{"id": "a", "label": "A"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "bento", "data": base}


class BentoTests(unittest.TestCase):
    def test_fixture_renders_spans(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-bento"><style>' + aa._BENTO_CSS + aa._BENTO_HOST_CSS + '</style><figcaption>'
                                            '幅ごとのベント格子（投稿の配置を再構成）</figcaption>'
                                            '<ul class="aa-bento-grid" style="--cols:4;--ncols:2">'))
        self.assertIn('<li class="aa-bento-card" data-bento-card="hero" style="--aa-c:var(--ui-accent,#9165c4);'
                      '--cs:2;--rs:1;--ns:2;--nrs:1"><h5>hero</h5></li>', fragment)
        self.assertIn('<li class="aa-bento-card" data-bento-card="media" style="--aa-c:#617083;'
                      '--cs:1;--rs:2;--ns:1;--nrs:2"><h5>media</h5></li>', fragment)
        self.assertEqual(re.findall(r'data-bento-card="([^"]+)"', fragment),
                         ["stats", "about", "hero", "media", "feat", "feed", "promo", "tasks", "card"])
        self.assertTrue(fragment.endswith('<h5>card</h5></li></ul></figure>'))
        self.assertIn("grid-auto-flow:row;", aa._BENTO_CSS)
        self.assertNotIn("grid-template-areas", fragment)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_defaults_and_empty_cells(self):
        data = aa.validate_figure(bento([{"id": "a", "label": "A", "tone": "", "col_span": "", "row_span": "",
                                          "body": ""}], columns=""))["data"]
        self.assertEqual(data, {"title": "格子", "columns": 4, "narrow": {"columns": 1}, "cards": [
            {"id": "a", "label": "A", "tone": "neutral", "col_span": 1, "row_span": 1}]})
        # Without narrow, the narrow layout is one column and ignores both spans.
        fragment = aa.figure_html(bento([{"id": "a", "label": "A", "col_span": 3, "row_span": 3}], columns=3))
        self.assertIn('style="--cols:3;--ncols:1"', fragment)
        self.assertIn("--cs:3;--rs:3;--ns:1;--nrs:1", fragment)
        fragment = aa.figure_html(bento([{"id": "a", "label": "A", "col_span": 1, "row_span": 2}],
                                        columns=1, narrow={"columns": 1}))
        self.assertIn("--cs:1;--rs:2;--ns:1;--nrs:1", fragment)

    def test_bodies(self):
        cards = [
            {"id": "s", "label": "流れ", "body": {"diagram": {"layout": "strip", "nodes": [
                {"id": "a", "label": "入力", "shape": "chip"}, {"id": "b", "label": "出力"}], "rows": [["a", "b"]]}}},
            {"id": "c", "label": "tasks", "body": {"checklist": {"sections": [
                {"heading": "今日", "items": [{"label": "見直す", "state": "done"}]}]}}},
            {"id": "m", "label": "feat", "body": {"ui-mock": {"parts": [{"kind": "chip", "text": "ON"}]}}},
            {"id": "b", "label": "mask", "body": {"bits": {"title": "別の題", "rows": [
                {"label": "mask", "cells": [{"text": "255"}]}]}}}]
        fragment = aa.figure_html(bento(cards))
        self.assertTrue(fragment.startswith('<figure class="aa-bento"><style>' + aa._BENTO_CSS + aa._BENTO_HOST_CSS + aa._BENTO_CHECKLIST_CSS + aa._STRIP_CSS
                                            + aa._STRIP_EXTRA_CSS + aa._MOCK_CSS + '</style>'))
        self.assertIn('<h5>流れ</h5><div class="aa-strip-box">', fragment)
        self.assertIn('<h5>tasks</h5><div class="aa-bento-body" data-bento-same-title><figure', fragment)
        self.assertIn('<h5>feat</h5><figure class="aa-mock aa-mock-window" role="img" aria-label="feat／ON">', fragment)
        self.assertIn('<h5>mask</h5><div class="aa-bento-body"><figure class="aa-bits">', fragment)
        self.assertIsNone(MOTION.search(fragment))
        plain = aa.figure_html(bento([{"id": "s", "label": "流れ", "body": {"diagram": {"layout": "strip", "nodes": [
            {"id": "a", "label": "入力"}], "rows": [["a"]]}}}]))
        self.assertIn(aa._STRIP_CSS + '</style>', plain)
        self.assertNotIn(aa._MOCK_CSS, plain)

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        assert_figure_round_trip(spec)
        template = aa.figure_html(aa.figure_template("bento"))
        self.assertTrue(template.endswith('<ul class="aa-bento-grid" style="--cols:4;--ncols:1"><li class="aa-bento-card" '
                                          'data-bento-card="card" style="--aa-c:#617083;--cs:1;--rs:1;--ns:1;--nrs:1">'
                                          '<h5>Card</h5></li></ul></figure>'))

    def test_limits(self):
        cards = [{"id": str(i), "label": "x" * 120, "col_span": 6, "row_span": 3} for i in range(16)]
        fragment = aa.figure_html(bento(cards, columns=6, narrow={"columns": 2}))
        self.assertEqual(fragment.count("<h5>"), 16)
        self.assertIn("--cs:6;--rs:3;--ns:2;--nrs:3", fragment)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(bento([{"id": bad + '"', "label": bad}], title=bad))
        self.assertNotIn("<img", fragment)
        self.assertIn('data-bento-card="&lt;img src=x onerror=alert(1)&gt;&quot;"', fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 3)

    def test_invalid_bentos_are_rejected(self):
        card = {"id": "a", "label": "A"}
        cases = {
            "no cards": {"cards": []},
            "17 cards": {"cards": [dict(card, id=str(i)) for i in range(17)]},
            "cards text": {"cards": "a"},
            "duplicate id": {"cards": [card, card]},
            "columns 0": {"columns": 0},
            "columns 7": {"columns": 7},
            "columns text": {"columns": "4"},
            "columns bool": {"columns": True},
            "col_span over columns": {"columns": 2, "cards": [dict(card, col_span=3)]},
            "col_span 0": {"cards": [dict(card, col_span=0)]},
            "row_span 4": {"cards": [dict(card, row_span=4)]},
            "row_span float": {"cards": [dict(card, row_span=1.0)]},
            "bad tone": {"cards": [dict(card, tone="pink")]},
            "empty label": {"cards": [dict(card, label=" ")]},
            "card extra": {"cards": [dict(card, area="a b")]},
            "areas string": {"areas": "'a a b'"},
            "narrow 3": {"narrow": {"columns": 3}},
            "narrow over columns": {"columns": 1, "narrow": {"columns": 2}},
            "narrow extra": {"narrow": {"columns": 1, "gap": 1}},
            "narrow text": {"narrow": 2},
            "body two": {"cards": [dict(card, body={"checklist": {}, "bits": {}})]},
            "body grid": {"cards": [dict(card, body={"grid": aa.figure_template("grid")["data"]})]},
            "body text": {"cards": [dict(card, body={"checklist": "a"})]},
            "body layered": {"cards": [dict(card, body={"diagram": {"nodes": ["a"], "edges": []}})]},
            "body bad": {"cards": [dict(card, body={"bits": {"rows": []}})]},
            "body list": {"cards": [dict(card, body=["bits"])]},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(bento(**data))

    def test_a_narrow_column_count_out_of_range_is_named(self):
        with self.assertRaisesRegex(ValueError, r"bento narrow\.columns must be an integer in 1\.\.2"):
            aa.make_figure("bento", title="t", columns=6, narrow={"columns": 3}, cards=[{"id": "a", "label": "A"}])
        with self.assertRaisesRegex(ValueError, r"bento columns must be an integer in 1\.\.6"):
            aa.make_figure("bento", title="t", columns=7, cards=[{"id": "a", "label": "A"}])

    def test_bento_is_a_frame_body(self):
        self.assertIn("bento", aa._FRAME_BODIES)
        frames = {"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {"title": "幅ごと", "frames": [
            {"label": "1100px · 4 cols", "bento": {"columns": 4, "cards": [{"id": "h", "label": "hero", "col_span": 2}]}},
            {"label": "444px · 1 col", "bento": {"columns": 1, "cards": [{"id": "h", "label": "hero"}]}}]}}
        fragment = aa.figure_html(frames)
        self.assertIn('<figcaption>① 1100px · 4 cols</figcaption><figure class="aa-bento">', fragment)
        self.assertEqual(fragment.count('<figure class="aa-bento">'), 2)


if __name__ == "__main__":
    unittest.main()
