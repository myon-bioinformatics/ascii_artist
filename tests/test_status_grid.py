"""Status blocks are a presentation of the existing exact matrix."""
import copy
import json
import unittest
from xml.etree import ElementTree as ET

import ascii_artist as aa


class StatusGridTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "matrix": [[0, 1, 0], [1, 0, 1]],
            "row_labels": ["条件 <1>", "条件 2"],
            "cell_style": "blocks",
            "items": [{"value": 0, "char": ".", "color": "#16a34a", "label": "正常"},
                      {"value": 1, "char": "!", "color": "#d97706", "label": "<異常>"}],
        }

    def test_roundtrip_and_same_matrix(self):
        original = copy.deepcopy(self.data)
        figure = aa.make_figure("grid", **self.data)
        self.assertEqual(aa.parse_figure_json(json.dumps(figure)), figure)
        self.assertEqual(aa.grid_text(figure["data"]), ".!.\n!.!")
        rendered = aa.figure_html(figure)
        self.assertIn("&lt;異常&gt;", rendered)
        self.assertIn("<details><summary>Text</summary>", rendered)
        root = ET.fromstring(aa.grid_svg(self.data))
        ns = {"s": "http://www.w3.org/2000/svg"}
        rects = root.findall("s:rect", ns)
        self.assertEqual(len(rects), 6)
        self.assertEqual([r.get("data-grid-value") for r in rects], list("010101"))
        self.assertEqual([r.get("fill") for r in rects], [
            "#16a34a", "#d97706", "#16a34a", "#d97706", "#16a34a", "#d97706"])
        for r in rects:
            self.assertEqual(r.get("rx"), ".12")
            self.assertGreater(float(r.get("width")), float(r.get("height")))
        self.assertGreater(float(rects[1].get("x")),
                           float(rects[0].get("x")) + float(rects[0].get("width")))
        labels = root.findall("s:text", ns)
        self.assertEqual([t.text for t in labels], original["row_labels"])
        self.assertEqual(self.data, original)

    def test_column_labels_preserve_cells_and_escape_text(self):
        data = {**self.data, "column_labels": ["M", "F <&>", "日本語の長い列名"]}
        original = copy.deepcopy(data)
        figure = aa.make_figure("grid", **data)
        self.assertEqual(aa.parse_figure_json(json.dumps(figure)), figure)
        self.assertEqual(aa.grid_text(figure["data"]), ".!.\n!.!")
        root = ET.fromstring(aa.grid_svg(data))
        ns = {"s": "http://www.w3.org/2000/svg"}
        headers = root.findall("s:text[@data-grid-column-label]", ns)
        self.assertEqual([t.text for t in headers], data["column_labels"])
        self.assertEqual([t.get("data-grid-column-label") for t in headers], ["0", "1", "2"])
        rects = root.findall("s:rect", ns)
        self.assertEqual([r.get("data-grid-value") for r in rects], list("010101"))
        self.assertEqual([r.get("data-grid-row") for r in rects], ["0"]*3 + ["1"]*3)
        for header, rect in zip(headers, rects[:3]):
            self.assertAlmostEqual(float(header.get("x")), float(rect.get("x")) + float(rect.get("width")) / 2)
            self.assertLess(float(header.get("y")), float(rect.get("y")))
        self.assertEqual(root.get("viewBox").split()[-1], "3")
        self.assertEqual(data, original)
        plain = {"matrix": [[0, 1]], "column_labels": ["M", "F"]}
        self.assertIn('data-grid-column-label="1"', aa.grid_html(plain))
        self.assertEqual(ET.fromstring(aa.grid_svg(plain)).get("viewBox"), "0 0 2 2")

    def test_strict_fields(self):
        for extra in ({"row_labels": ["one"]}, {"row_labels": [1, 2]},
                      {"row_labels": ["", "x"]}, {"row_labels": ["界"*33, "x"]},
                      {"column_labels": ["one"]}, {"column_labels": "MFA"},
                      {"column_labels": [1, "F", "A"]}, {"column_labels": ["", "F", "A"]},
                      {"column_labels": ["界"*33, "F", "A"]},
                      {"cell_style": "other"}, {"cell_style": True}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                aa.make_figure("grid", **{**self.data, **extra})

    def test_default_square_projection_unchanged(self):
        data = {k: v for k, v in self.data.items() if k not in ("row_labels", "cell_style")}
        self.assertEqual(aa.grid_svg(data), aa.grid_svg({**data, "cell_style": "square"}))
        root = ET.fromstring(aa.grid_svg(data))
        self.assertEqual(root.get("viewBox"), "0 0 3 2")
        self.assertEqual(root.get("shape-rendering"), "crispEdges")
        rect = root.find("{http://www.w3.org/2000/svg}rect")
        self.assertEqual((rect.get("x"), rect.get("width"), rect.get("rx")), ("0", "1", None))
