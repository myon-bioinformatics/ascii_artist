"""Strict number-line JSON, safe SVG and stdlib CLI regression tests."""
import json, tempfile, unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from ascii_artist import axis_fence_html, axis_html, axis_markdown, AXIS_SCHEMA, parse_axis_json, validate_axis
from ascii_artist_cli_test_support import run_cli

ROOT = Path(__file__).resolve().parents[1]


def figure():
    return {
        "schema": AXIS_SCHEMA,
        "title": '条件の図 <script>alert("x")</script>',
        "caption": "記録済みの状態だけを表示",
        "min": 0, "max": 150, "ticks": 3,
        "rows": [
            {"label": "条件付きの値域",
             "segments": [{"from": 0, "to": 100, "closed_end": False}]},
            {"label": "経験的な目安",
             "segments": [{"from": 15, "to": 30, "style": "dashed", "arrow": "end"}]},
            {"label": "候補値",
             "markers": [
                 {"value": 20, "symbol": "dot", "tone": "success", "label": "範囲内"},
                 {"value": 70, "symbol": "ring", "tone": "warning", "label": "要確認"},
                 {"value": 130, "symbol": "cross", "tone": "danger", "label": "除外"},
             ]},
        ],
    }


class AxisChartTests(unittest.TestCase):
    def test_json_roundtrip_and_does_not_change_input(self):
        original = figure()
        encoded = json.dumps(original, ensure_ascii=False).encode()
        self.assertEqual(validate_axis(original), parse_axis_json(encoded))
        self.assertEqual(original["rows"][0]["segments"][0], {"from": 0, "to": 100, "closed_end": False})
        self.assertEqual(parse_axis_json(encoded.decode())["direction"], "ltr")

    def test_svg_escaped_accessible_and_script_free(self):
        result = axis_html(figure())
        self.assertIn("&lt;script&gt;", result)
        self.assertNotIn("<script>", result)
        self.assertIn('role="img"', result)
        self.assertIn('stroke-dasharray=', result)
        self.assertIn("範囲内", result)
        self.assertEqual(ET.fromstring(result).tag, "figure")

    def test_native_canvas_scrolls_without_shrinking_labels_or_caption(self):
        root = ET.fromstring(axis_html(figure()))
        scroller = root.find("div[@data-axis-scroll]")
        self.assertIsNotNone(scroller)
        self.assertEqual(scroller.attrib["tabindex"], "0")
        self.assertEqual(scroller.attrib["role"], "region")
        self.assertEqual(scroller.attrib["aria-label"], figure()["title"])
        self.assertIsNotNone(root.find("figcaption"))
        svg = scroller.find("{http://www.w3.org/2000/svg}svg")
        self.assertEqual(svg.attrib["viewBox"], "0 0 800 346")
        self.assertIn("min-width:800px", svg.attrib["style"])
        self.assertNotIn("width:100%", svg.attrib["style"])

    def test_markdown_producer_and_fence_bridge(self):
        spec = figure()
        source = axis_markdown(spec)
        fence = chr(96) * 3
        self.assertTrue(source.startswith(fence + "ascii-axis\n"))
        body = source.split("\n", 1)[1].rsplit("\n" + fence, 1)[0]
        self.assertEqual(axis_fence_html(body), axis_html(spec))
        self.assertNotIn("<script>", axis_fence_html(body))

    def test_optional_rtl_and_alignment(self):
        spec = figure()
        spec["direction"] = "rtl"
        spec["align"] = "right"
        html = axis_html(spec)
        self.assertIn("text-align:right", html)
        self.assertIn('x1="766.000"', html)
        self.assertNotEqual(html, axis_html(figure()))

    def test_strict_invalid_fields_ranges_and_values(self):
        cases = [
            lambda s: s.update(extra=True),
            lambda s: s.update(schema="unknown/1"),
            lambda s: s.update(min=True),
            lambda s: s.update(max=float("inf")),
            lambda s: s.update(max=10**400),
            lambda s: s.update(min=150),
            lambda s: s.update(ticks=0),
            lambda s: s.update(ticks=True),
            lambda s: s.update(rows=[]),
            lambda s: s["rows"][0].update(extra=1),
            lambda s: s["rows"][0]["segments"][0].update(to=151),
            lambda s: s["rows"][0]["segments"][0].update(closed_end=0),
            lambda s: s["rows"][2]["markers"][0].update(value=float("nan")),
            lambda s: s["rows"][2]["markers"][0].update(tone="javascript"),
            lambda s: s["rows"][2]["markers"][0].update(symbol="<svg>"),
            lambda s: s.update(direction="north"),
            lambda s: s.update(align="justify"),
            lambda s: s["rows"][0].update(label="bad\nline"),
        ]
        for change in cases:
            spec = figure()
            change(spec)
            with self.subTest(spec=repr(spec)[:160]), self.assertRaises(ValueError):
                validate_axis(spec)

    def test_a_row_with_neither_segments_nor_markers_is_refused_by_name(self):
        row = {"schema": AXIS_SCHEMA, "title": "t", "min": 0, "max": 1}
        for empty in ({"label": "r"}, {"label": "r", "segments": [], "markers": []}):
            with self.assertRaisesRegex(ValueError, "each row needs a segment or a marker"):
                validate_axis({**row, "rows": [empty]})
        self.assertTrue(validate_axis({**row, "rows": [{"label": "r", "markers": [{"value": 0}]}]}))

    def test_json_parser_is_bounded_and_rejects_duplicates(self):
        for raw in (
            '{"schema":"ascii-artist-axis/1","schema":"again"}',
            '{"nested":{"a":1,"a":2}}',
            '{"a":NaN}',
            '{"a":Infinity}',
            '{"a":-Infinity}',
            '[]',
            '{',
            b'\xff',
            b' ' * (256 * 1024 + 1),
            '"\ud800"',
        ):
            with self.subTest(raw=repr(raw)[:60]), self.assertRaises(ValueError):
                parse_axis_json(raw)

    def test_cli_stdin_file_and_failure(self):
        source = json.dumps(figure(), ensure_ascii=False)
        script = ROOT / "ascii_artist.py"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cached.json"
            path.write_text(source, encoding="utf-8")
            for args, input_text in ((("-",), source), ((str(path),), None)):
                run = run_cli(script, "axis-chart", *args, python_options=("-S",),
                              cwd=ROOT, stdin=input_text, timeout=20)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertIn("<svg ", run.stdout)
                self.assertFalse(run.timed_out)
            invalid = run_cli(script, "axis-chart", "-", python_options=("-S",),
                              cwd=ROOT, stdin='{"rows":[]}', timeout=20)
            self.assertEqual(invalid.returncode, 2)
            self.assertFalse(invalid.stdout)
            path.write_bytes(b" " * (256 * 1024 + 1))
            oversized = run_cli(script, "axis-chart", str(path),
                                python_options=("-S",), cwd=ROOT, timeout=20)
            self.assertEqual(oversized.returncode, 2)
            self.assertIn("exceeds 256KiB", oversized.stderr)
            self.assertFalse(oversized.stdout)

if __name__ == "__main__":
    unittest.main()
