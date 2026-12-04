"""RFP: keep ascii-axis a recorded number-line; numerical charts and graph paths belong elsewhere."""
import copy
import json
import unittest
from xml.etree import ElementTree as ET

import ascii_artist as aa


class RichAxisTests(unittest.TestCase):
    def spec(self):
        return dict(schema=aa.AXIS_SCHEMA, title="運行予定の模式図",
                    min=0, max=3, ticks=3,
                    tick_labels=["T0", "T1", "T2", "T3"],
                    rows=[{"label": "A", "segments": [{"from": 0, "to": 3,
                           "tone": "success", "endpoints": False}]},
                          {"label": "B", "markers": [{"value": 2,
                           "symbol": "cross", "tone": "danger"}]}],
                    regions=[{"from": 0.7, "to": 1.3, "label": "保存地点",
                              "style": "dashed", "tone": "info"}],
                    legend=[{"label": "処理A", "tone": "success"},
                            {"label": "意図的な異常", "tone": "danger"}])

    def test_recorded_number_line_roundtrip_and_original_unchanged(self):
        spec = self.spec()
        original = copy.deepcopy(spec)
        figure = aa.make_figure("axis", **spec)
        self.assertEqual(aa.parse_figure_json(json.dumps(figure)), figure)
        rendered = aa.figure_html(figure)
        self.assertEqual(rendered, aa.axis_html(spec))
        self.assertEqual(spec, original)
        svg = ET.fromstring(rendered[rendered.index("<svg"):rendered.index("</svg>") + 6])
        ns = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(len(svg.findall("s:rect", ns)), 1)
        self.assertEqual(len(svg.findall("s:circle", ns)), 0)
        self.assertEqual(len(svg.findall("s:path", ns)), 1)
        self.assertIn("保存地点", rendered)
        self.assertIn("T0", rendered)
        self.assertIn("意図的な異常", rendered)

    def test_strict_fields_and_bounds(self):
        base = self.spec()
        cases = [
            {"tick_labels": ["T0", "T1"]},
            {"regions": [{"from": -1, "to": 1}]},
            {"legend": [{"label": "bad", "tone": "bogus"}]},
            {"rows": []},
            {"series": [{"label": "s", "points": [[0, 1]]}]},
            {"y_min": 0}, {"y_max": 2}, {"y_ticks": 3},
            {"vlines": [{"value": 1}]},
            {"links": [{"from_row": 0, "from_value": 0,
                        "to_row": 0, "to_value": 1, "curve": "s"}]},
            {"rows": [{"label": "A", "segments": [
                {"from": 0, "to": 3, "endpoints": "false"}]}]},
        ]
        for extra in cases:
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                aa.validate_axis({**base, **extra})

    def test_graph_feedback_cannot_bypass_existing_dag_validation(self):
        nodes = [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}]
        forward = {"source": "a", "target": "b"}
        for edge in ({"source": "b", "target": "a"},
                     {"source": "b", "target": "a", "direction": "back"}):
            with self.subTest(edge=edge), self.assertRaises(ValueError):
                aa.make_figure("diagram", title="cycle", layout="cards",
                               nodes=nodes, edges=[forward, edge])

    def test_escape_new_labels(self):
        spec = self.spec()
        spec["tick_labels"][0] = "<script>"
        spec["regions"][0]["label"] = "<img src=x>"
        spec["legend"][0]["label"] = "<b>"
        rendered = aa.axis_html(spec)
        for raw in ("<script>", "<img src=x>", "<b>"):
            self.assertNotIn(raw, rendered)
