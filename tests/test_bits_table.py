"""bits figure: rows of equal-width octet or bit cells with column spans."""
import re
import unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip

ROOT = Path(__file__).resolve().parents[1]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "subnet-mask-bits.toon").read_bytes(), input_format="toon")


def bits(**data):
    base = {"title": "フラグ", "rows": [{"cells": [{"text": "1"}, {"text": "0", "tone": ""}]}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "bits", "data": base}


class BitsTests(unittest.TestCase):
    def test_fixture_renders_cells_labels_and_spans(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-bits"><style>'))
        self.assertIn('style="grid-template-columns:repeat(4,minmax(0,1fr))"', fragment)
        self.assertEqual(fragment.count('<div class="aa-bits-cell"'), 8)
        self.assertIn('<div class="aa-bits-label">IPアドレス</div><div class="aa-bits-cell" style="--aa-c:#318ca8">192</div>',
                      fragment)
        self.assertIn('<div class="aa-bits-cell" style="--aa-c:#b87c2d">0</div>', fragment)
        self.assertIn('<div class="aa-bits-span" style="--aa-c:#318ca8;grid-column:1/4">ネットワーク部 (/24)</div>'
                      '<div class="aa-bits-span" style="--aa-c:#b87c2d;grid-column:4/5">ホスト部</div></div></div>',
                      fragment)
        self.assertIn("font-variant-numeric:tabular-nums", fragment)
        self.assertTrue(fragment.endswith("<p>説明用のアドレスで、実在の機器の設定ではない。</p></figure>"))
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        assert_figure_round_trip(spec)
        template = aa.figure_html(aa.figure_template("bits"))
        self.assertIn('<div class="aa-bits-label">Bits</div>', template)
        self.assertIsNone(MOTION.search(template))

    def test_default_columns_wrapped_bits_and_blanks(self):
        data = aa.validate_figure(bits(columns=""))["data"]
        self.assertEqual((data["columns"], data["spans"], data["rows"][0]["label"]), (2, [], ""))
        self.assertEqual([c["tone"] for c in data["rows"][0]["cells"]], ["neutral", "neutral"])
        fragment = aa.figure_html(bits())
        self.assertNotIn('<div class="aa-bits-label">', fragment)
        self.assertTrue(fragment.endswith("</div></div></figure>"))
        octet = [{"text": b} for b in "11000000"]
        wrapped = aa.figure_html(bits(columns=8, rows=[{"label": f"{i}", "cells": octet} for i in range(4)],
                                      spans=[{"from": 1, "to": 8, "label": "第1オクテット", "tone": ""}]))
        self.assertEqual(wrapped.count('<div class="aa-bits-cell"'), 32)
        self.assertIn("repeat(8,minmax(0,1fr))", wrapped)
        self.assertIn("grid-column:1/9", wrapped)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(bits(title=bad, caption=bad, rows=[{"label": bad, "cells": [{"text": "<b>"}]}],
                                       spans=[{"from": 1, "to": 1, "label": bad}]))
        self.assertNotIn("<img", fragment)
        self.assertNotIn("<b>", fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 5)

    def test_invalid_bits_are_rejected(self):
        cell = {"text": "1"}
        cases = {
            "no rows": {"rows": []},
            "17 rows": {"rows": [{"cells": [cell]}] * 17},
            "rows not objects": {"rows": ["x"]},
            "first row no list": {"rows": [{"cells": "x"}]},
            "columns 17": {"columns": 17, "rows": [{"cells": [cell] * 17}]},
            "columns zero": {"columns": 0},
            "columns text": {"columns": "2"},
            "row mismatch": {"rows": [{"cells": [cell, cell]}, {"cells": [cell]}]},
            "long cell": {"rows": [{"cells": [{"text": "x" * 17}]}]},
            "empty cell": {"rows": [{"cells": [{"text": " "}]}]},
            "cell tone": {"rows": [{"cells": [{"text": "1", "tone": "pink"}]}]},
            "row field": {"rows": [{"cells": [cell], "note": "x"}]},
            "spans type": {"spans": {}},
            "17 spans": {"spans": [{"from": 1, "to": 1, "label": "s"}] * 17},
            "span past end": {"spans": [{"from": 1, "to": 3, "label": "s"}]},
            "span reversed": {"spans": [{"from": 2, "to": 1, "label": "s"}]},
            "span overlap": {"spans": [{"from": 1, "to": 2, "label": "s"}, {"from": 2, "to": 2, "label": "t"}]},
            "span text": {"spans": [{"from": "1", "to": 1, "label": "s"}]},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(bits(**data))


SGR = re.compile(r"\x1b\[[0-9;]*m")


def test_template():
    assert aa.figure_text(aa.figure_template("bits")) == "\n".join([
        "Untitled bits", "Bits", "┌───┬───┐", "│ 1 │ 0 │", "└───┴───┘"])


def test_rows_spans_caption_and_tones():
    spec = aa.make_figure("bits", title="T", caption="cap", rows=[
        {"label": "addr", "cells": [{"text": "192", "tone": "info"}, {"text": "1"}, {"text": "全角"}]},
        {"cells": [{"text": "255"}, {"text": "0"}, {"text": "x"}]}],
        spans=[{"from": 1, "to": 2, "label": "net", "tone": "success"}, {"from": 3, "to": 3, "label": "host"}])
    assert aa.figure_text(spec) == "\n".join([
        "T", "addr", "┌──────┬──────┬──────┐", "│ 192  │  1   │ 全角 │", "└──────┴──────┴──────┘",
        "┌──────┬──────┬──────┐", "│ 255  │  0   │  x   │", "└──────┴──────┴──────┘",
        "1–2 net", "3 host", "cap"])
    out = aa.figure_text(spec, color=True)
    assert "\x1b[36m192\x1b[0m" in out and "1–2 \x1b[32mnet\x1b[0m" in out
    assert SGR.sub("", out) == aa.figure_text(spec)


def test_center_puts_the_odd_cell_on_the_right():
    assert aa._center("ab", 2, 5) == " ab  "
    assert aa._center("\x1b[31mab\x1b[0m", 2, 4) == " \x1b[31mab\x1b[0m "


if __name__ == "__main__":
    unittest.main()
