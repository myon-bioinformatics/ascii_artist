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

    def test_strict_fields(self):
        for extra in ({"row_labels": ["one"]}, {"row_labels": [1, 2]},
                      {"row_labels": ["", "x"]}, {"row_labels": ["界"*33, "x"]},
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
