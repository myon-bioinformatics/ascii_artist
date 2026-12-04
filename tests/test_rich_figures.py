import unittest

import ascii_artist as aa


class RichAxisAndDiagramTests(unittest.TestCase):
    def test_timeline_with_tick_labels_regions_links_and_legend(self):
        spec = aa.make_figure(
            "axis",
            schema=aa.AXIS_SCHEMA,
            title="複数の処理を運行予定表として管理する",
            min=0,
            max=3,
            ticks=3,
            tick_labels=["T0", "T1", "T2", "T3"],
            rows=[
                {
                    "label": "A",
                    "segments": [{"from": 0, "to": 3, "tone": "success", "endpoints": False}],
                    "markers": [{"value": 0, "tone": "success"}, {"value": 1, "tone": "success"},
                                {"value": 2, "tone": "success"}, {"value": 3, "tone": "success"}],
                },
                {
                    "label": "B",
                    "segments": [{"from": 0, "to": 3, "tone": "info", "endpoints": False}],
                    "markers": [{"value": 0, "tone": "info"}, {"value": 1, "tone": "info"},
                                {"value": 2, "symbol": "cross", "tone": "danger"}, {"value": 3, "tone": "info"}],
                },
            ],
            regions=[{"from": 0.7, "to": 1.3, "label": "保存地点", "style": "dashed", "tone": "info"}],
            links=[
                {"from_row": "A", "from_value": 1, "to_row": "B", "to_value": 2,
                 "style": "dashed", "tone": "danger", "arrow": False},
                {"from_row": "B", "from_value": 2, "to_row": "B", "to_value": 1,
                 "style": "solid", "tone": "danger", "label": "復元・再実行", "arrow": True},
            ],
            legend=[
                {"label": "処理A", "tone": "success"},
                {"label": "処理B", "tone": "info"},
                {"label": "意図的な異常", "tone": "danger"},
            ],
        )
        html = aa.figure_html(spec)
        self.assertIn("T0", html)
        self.assertIn("保存地点", html)
        self.assertIn("復元・再実行", html)
        self.assertIn("意図的な異常", html)
        self.assertIn("<polygon", html)
        self.assertEqual(aa.validate_figure(spec), aa.validate_figure(aa.parse_figure_json(
            aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n```", 1)[0]
        )))

    def test_state_tracking_pills_and_s_curves(self):
        spec = aa.make_figure(
            "axis",
            schema=aa.AXIS_SCHEMA,
            title="識別子と来歴の追跡",
            min=0,
            max=2,
            ticks=2,
            tick_labels=["初期状態", "並べ替え後", "複製・更新後"],
            rows=[
                {"label": "Lane 1", "markers": [
                    {"value": 0, "label": "A: ID 2", "symbol": "pill", "tone": "info"},
                    {"value": 1, "label": "B: ID 3", "symbol": "pill", "tone": "neutral"},
                    {"value": 2, "label": "B: ID 3", "symbol": "pill", "tone": "neutral"},
                ]},
                {"label": "Lane 2", "markers": [
                    {"value": 0, "label": "B: ID 3", "symbol": "pill", "tone": "neutral"},
                    {"value": 1, "label": "A: ID 2", "symbol": "pill", "tone": "info"},
                    {"value": 2, "label": "A': ID 2", "symbol": "pill", "tone": "info"},
                ]},
                {"label": "Lane 3", "markers": [
                    {"value": 2, "label": "A\": ID 5", "symbol": "pill", "tone": "success"},
                ]},
            ],
            links=[
                {"from_row": 0, "from_value": 0, "to_row": 1, "to_value": 1, "tone": "info", "arrow": False},
                {"from_row": 1, "from_value": 0, "to_row": 0, "to_value": 1, "tone": "neutral", "arrow": False},
                {"from_row": 1, "from_value": 1, "to_row": 2, "to_value": 2, "style": "dashed", "tone": "success", "arrow": False},
            ],
        )
        html = aa.figure_html(spec)
        self.assertIn("<rect ", html)
        self.assertIn("A: ID 2", html)
        self.assertIn("初期状態", html)

    def test_2d_series_chart_and_progress_bars(self):
        chart = aa.make_figure(
            "axis",
            schema=aa.AXIS_SCHEMA,
            title="共有文法の費用シミュレーター",
            min=0,
            max=20,
            ticks=4,
            y_min=0,
            y_max=4000,
            y_ticks=4,
            series=[
                {"label": "非圧縮", "tone": "neutral", "points": [[0, 0], [16, 3200], [20, 4000]]},
                {"label": "文法費用込み", "tone": "success", "points": [[0, 500], [16, 1780], [20, 2100]]},
            ],
            vlines=[{"value": 16, "label": "16 回", "style": "dashed", "tone": "neutral"}],
            legend=[{"label": "非圧縮", "tone": "neutral"}, {"label": "文法費用込み", "tone": "success"}],
        )
        html = aa.figure_html(chart)
        self.assertIn("<polyline", html)
        self.assertIn("16 回", html)
        self.assertIn("4000", html)

        bars = aa.make_figure(
            "axis",
            schema=aa.AXIS_SCHEMA,
            title="変異耐性率 84%",
            min=0,
            max=100,
            ticks=2,
            rows=[
                {"label": "配置変異", "segments": [{"from": 0, "to": 100, "tone": "success", "endpoints": False, "label": "100%"}]},
                {"label": "関数名変異", "segments": [{"from": 0, "to": 90, "tone": "warning", "endpoints": False, "label": "90%"}]},
                {"label": "複合変異", "segments": [{"from": 0, "to": 50, "tone": "warning", "endpoints": False, "label": "50%"}]},
            ],
        )
        bar_html = aa.figure_html(bars)
        self.assertIn("100%", bar_html)
        self.assertNotIn("<circle", bar_html)

    def test_diagram_back_edge_feedback_loop(self):
        spec = aa.make_figure(
            "diagram",
            title="目指したいリファクタリング",
            layout="cards",
            appearance="tinted",
            connections="lines",
            nodes=[
                {"id": "analyze", "label": "構造・スコープ解析", "tone": "neutral"},
                {"id": "change", "label": "意図的な構造変更", "tone": "success"},
                {"id": "unify", "label": "正規実装への集約", "tone": "neutral"},
            ],
            edges=[
                {"source": "analyze", "target": "change", "tone": "neutral"},
                {"source": "change", "target": "unify", "tone": "success"},
                {"source": "unify", "target": "analyze", "label": "再検査・継続改善",
                 "style": "dashed", "tone": "success", "direction": "back"},
            ],
        )
        html = aa.figure_html(spec)
        self.assertIn('data-diagram-edge-direction="back"', html)
        self.assertIn("再検査・継続改善", html)

    def test_negative_validation_and_escaping(self):
        base = aa.figure_template("axis")["data"]
        bad_cases = [
            {**base, "tick_labels": ["T0", "T1"]},  # wrong length for ticks=3
            {**base, "regions": [{"from": -1, "to": 10}]},
            {**base, "links": [{"from_row": "missing", "from_value": 0, "to_row": 0, "to_value": 10}]},
            {**base, "links": [{"from_row": 0, "from_value": 0, "to_row": 0, "to_value": 999}]},
            {**base, "legend": [{"label": "ok", "tone": "bogus"}]},
            {**base, "series": [{"label": "s", "points": [[0, 1]]}], "y_min": 10, "y_max": 0},
            {**base, "series": [{"label": "s", "points": [[0, 999]]}], "y_min": 0, "y_max": 100},
        ]
        for bad in bad_cases:
            with self.subTest(bad=repr(bad)[:120]), self.assertRaises(ValueError):
                aa.validate_axis(bad)

        with self.assertRaises(ValueError):
            aa.make_figure(
                "diagram", title="Bad", layout="cards",
                nodes=[{"id": "a", "label": "A"}],
                edges=[{"source": "a", "target": "missing", "direction": "back"}],
            )

        xss = aa.make_figure(
            "axis", schema=aa.AXIS_SCHEMA, title="Escape", min=0, max=1, ticks=1,
            tick_labels=["<script>", "<b>"],
            rows=[{"label": "R", "markers": [{"value": 0, "symbol": "pill", "label": "<img src=x>"}]}],
            legend=[{"label": "<script>alert(1)</script>", "tone": "info"}],
        )
        rendered = aa.figure_html(xss)
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("<img", rendered)


if __name__ == "__main__":
    unittest.main()
