"""card-board groups (A8): section heading rows inside the grid, each card in exactly one group."""
import re, unittest

import ascii_artist as aa

MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)


def board(groups, cards=None, **data):
    cards = cards if cards is not None else [
        {"id": i, "title": i.upper(), "lines": [{"text": "一行"}]} for i in ("a", "b", "c")]
    base = {"title": "目録", "cards": cards, "groups": groups}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": base}


class CardBoardGroupTests(unittest.TestCase):
    def test_heading_rows_and_order(self):
        groups = [{"label": "[01] 分析の中心", "ids": ["c"]}, {"label": "[02] 端末とアプリ", "ids": ["b", "a"]}]
        spec = board(groups, numbered=True, table={"columns": [{"key": "k", "label": "K"}]},
                     cards=[{"id": i, "title": i.upper(), "lines": [{"text": "一行"}], "facts": {"k": i}}
                            for i in ("a", "b", "c")])
        data = aa.validate_figure(spec)["data"]
        self.assertEqual([c["id"] for c in data["cards"]], ["c", "b", "a"])
        self.assertEqual(data["groups"], groups)
        self.assertEqual(aa.validate_figure({"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": data})["data"], data)
        fragment = aa.figure_html(spec)
        self.assertIn(aa._BOARD_CSS + aa._BOARD_GROUP_CSS + '</style>', fragment)
        self.assertEqual(re.findall(r'<li class="aa-board-group"><h5>([^<]+)</h5></li>|data-board-card="(\w)"', fragment),
                         [("[01] 分析の中心", ""), ("", "c"), ("[02] 端末とアプリ", ""), ("", "b"), ("", "a")])
        self.assertIn('<strong>1. C</strong>', fragment)
        self.assertIn('<strong>3. A</strong>', fragment)
        self.assertLess(fragment.index('<th scope="row" data-label="パターン">C'), fragment.index('<th scope="row" data-label="パターン">A'))
        self.assertIsNone(MOTION.search(fragment))
        text = aa.figure_text(spec)
        self.assertIn("\n\n[01] 分析の中心\n\n1. C\n  一行\n  K: c\n\n[02] 端末とアプリ\n\n2. B\n", text)

    def test_rows_layout_and_no_groups(self):
        fragment = aa.figure_html(board([{"label": "全部", "ids": ["a", "b", "c"]}], layout="rows"))
        self.assertIn('<ul class="aa-board-grid aa-board-rows"><li class="aa-board-group"><h5>全部</h5></li>', fragment)
        plain = aa.figure_html({"schema": aa.FIGURE_SCHEMA, "kind": "card-board",
                                "data": {"title": "目録", "cards": [{"id": "a", "title": "A", "lines": [{"text": "x"}]}]}})
        self.assertNotIn("aa-board-group", plain)
        self.assertNotIn("groups", aa.validate_figure(aa.figure_template("card-board"))["data"])

    def test_labels_are_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(board([{"label": bad, "ids": ["a", "b", "c"]}]))
        self.assertNotIn("<img", fragment)
        self.assertIn("<h5>&lt;img src=x onerror=alert(1)&gt;</h5>", fragment)

    def test_invalid_groups_are_rejected(self):
        cases = {
            "empty list": [],
            "not a list": {"label": "x", "ids": ["a"]},
            "17 groups": [{"label": "x", "ids": ["a", "b", "c"]}] + [{"label": "y", "ids": ["a"]}] * 16,
            "missing card": [{"label": "x", "ids": ["a", "b"]}],
            "card twice": [{"label": "x", "ids": ["a", "b", "c"]}, {"label": "y", "ids": ["a"]}],
            "unknown id": [{"label": "x", "ids": ["a", "b", "c", "z"]}],
            "empty ids": [{"label": "x", "ids": []}, {"label": "y", "ids": ["a", "b", "c"]}],
            "ids text": [{"label": "x", "ids": "a,b,c"}],
            "id number": [{"label": "x", "ids": ["a", "b", "c", 1]}],
            "empty label": [{"label": " ", "ids": ["a", "b", "c"]}],
            "label 121": [{"label": "x" * 121, "ids": ["a", "b", "c"]}],
            "extra field": [{"label": "x", "ids": ["a", "b", "c"], "level": 5}],
            "missing label": [{"ids": ["a", "b", "c"]}],
        }
        for name, groups in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(board(groups))


if __name__ == "__main__":
    unittest.main()
