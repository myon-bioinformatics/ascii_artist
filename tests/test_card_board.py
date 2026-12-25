"""card-board figure: one validated set of cards drawn as a grid and as a table."""
import copy, json, re, subprocess, sys, unittest
from unittest import mock
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3


def board_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "agent-pattern-board.toon").read_bytes(), input_format="toon")


def board(**data):
    base = {"title": "盤", "cards": [{"id": "a", "title": "A", "lines": [{"text": "一行"}]}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": base}


TABLE = {"columns": [{"key": "cost", "label": "コスト", "scale": "ordinal"},
                     {"key": "note", "label": "メモ"}],
         "scale": ["低", "高"]}


class CardBoardTests(unittest.TestCase):
    def test_terminal_badges_preserve_plain_text_and_escape_controls(self):
        spec = board(numbered=True, footer="末尾")
        card = spec["data"]["cards"][0]
        card.update(badge="ask", badge_tone="warning", href="https://example.org/")
        card["lines"][0]["text"] = "日本語\u009b31m\u202e読める"
        plain = aa.figure_text(spec)
        color = aa.figure_text(spec, color=True)
        self.assertEqual(re.sub(r"\x1b\[[0-9;]+m", "", color), plain)
        self.assertIn("\x1b[33m[ask]\x1b[0m 1. A", color)
        self.assertIn("日本語\\u009b31m\\u202e読める", plain)
        self.assertIn("https://example.org/", plain)
        self.assertNotIn("\x1b", plain)
        self.assertTrue(plain.endswith("末尾"))

    def test_terminal_board_cli_and_unsupported_figure(self):
        spec = board()
        result = subprocess.run([sys.executable, "-S", str(ROOT / "ascii_artist.py"), "figure", "--to", "text"],
                                input=json.dumps(spec), capture_output=True, text=True, encoding="utf-8", check=True)
        self.assertEqual(result.stdout, aa.figure_text(spec) + "\n")
        self.assertIn("\n[Single] 単一実行\n  1体が最初から最後まで担当\n  小さい修正はこれが最速\n  🤖 担当\n   ↓\n  ✓ 完了\n",
                      aa.figure_text(board_spec()))
        with mock.patch.dict(aa._FIGURE_ANSI):
            del aa._FIGURE_ANSI["diagram"]          # stands in for a kind without a terminal renderer
            with self.assertRaisesRegex(ValueError, "ANSI requires"):
                aa.figure_text(aa.figure_template("diagram"), color=True)

    def test_pattern_board_renders_grid_legend_and_table(self):
        spec = board_spec()
        fragment = aa.figure_html(spec)
        self.assertEqual(fragment.count('<li class="aa-board-card" data-board-card="'), 12)
        self.assertEqual(fragment.count('<span class="aa-board-mark" aria-hidden="true">'), 6)
        self.assertEqual(fragment.count("<tr><th scope=\"row\""), 12)
        self.assertEqual(fragment.count('<span class="aa-board-badge"'), 12)
        self.assertEqual(fragment.count('<p class="aa-board-line aa-board-warn">'), 12)
        self.assertEqual(fragment.count('<span class="aa-board-pill"'), 24)
        self.assertEqual(fragment.count('<div class="aa-strip-box">'), 12)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIn(".aa-strip-box{", fragment)
        self.assertIn("minmax(min(100%,max(15rem,calc((100% - 2.25rem)/4))),1fr)", fragment)
        self.assertIn('<caption>早見表</caption><thead><tr><th scope="col">パターン</th>', fragment)
        self.assertIn('<th scope="row" data-label="パターン">盲検2本 <small>Blind Review</small></th>',
                      fragment)
        self.assertIn('<td data-label="コスト"><span class="aa-board-pill" style="--aa-c:#c44747">高</span></td>',
                      fragment)
        self.assertIn('<span class="aa-board-pill" style="--aa-c:#b87c2d">中</span>', fragment)
        self.assertIn('<li style="--aa-c:#617083"><span class="aa-board-mark" aria-hidden="true">✓</span>完了</li>',
                      fragment)
        data = spec["data"]
        self.assertEqual(data["cards"][0]["diagram"]["title"], "単一実行")
        self.assertEqual((data["layout"], data["columns"], data["numbered"], data["tags"]), ("grid", 4, False, []))

    def test_round_trip_and_normalization_is_idempotent(self):
        spec = board_spec()
        page = aa.figure_html(spec)
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), page)
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_template("card-board")
        self.assertIn('<figure class="aa-board">', aa.figure_html(template))
        self.assertNotIn("aa-strip-box", aa.figure_html(template))

    def test_optional_header_footer_links_tones_and_strong_words(self):
        fragment = aa.figure_html(board(
            numbered=True, tags=["L2", "L3"], footer="注記", caption="説明", columns=1,
            legend=[],
            cards=[{"id": "a", "title": "A", "href": "https://example.org/a", "badge": "x", "badge_tone": "",
                    "lines": [{"text": "**赤**い語", "tone": "warn"}, {"text": "Like **it", "tone": "tip"},
                              {"text": "空****", "tone": ""}]},
                   {"id": "b", "title": "B", "lines": [{"text": "b"}]}]))
        self.assertIn('<figcaption>盤<span class="aa-board-tags"><span class="aa-board-tag">L2</span>'
                      '<span class="aa-board-tag">L3</span></span></figcaption><p>説明</p>', fragment)
        self.assertIn('<strong><a href="https://example.org/a">1. A</a></strong>'
                      '<span class="aa-board-badge" style="--aa-c:#318ca8">x</span>', fragment)
        self.assertIn("<strong>2. B</strong>", fragment)
        self.assertIn('<p class="aa-board-line aa-board-warn"><strong>赤</strong>い語</p>', fragment)
        self.assertIn('<p class="aa-board-line aa-board-tip">Like **it</p>', fragment)
        self.assertIn('<p class="aa-board-line">空****</p>', fragment)
        self.assertIn('<p class="aa-board-footer">注記</p></figure>', fragment)
        self.assertIn("minmax(min(100%,max(15rem,calc((100% - 0rem)/1))),1fr)", fragment)
        self.assertNotIn("<ul class=\"aa-board-legend\"", fragment)
        self.assertNotIn("<table", fragment)

    def test_rows_layout_puts_text_beside_the_diagram(self):
        strip = {"layout": "strip", "nodes": [{"id": "n", "label": "N"}], "rows": [["n"]]}
        fragment = aa.figure_html(board(layout="rows", table=dict(TABLE, title="表", row_label="項目"), cards=[
            {"id": "a", "title": "A", "diagram": strip, "lines": [{"text": "a"}],
             "facts": {"cost": "高", "note": "メモ"}}]))
        self.assertIn('<ul class="aa-board-grid aa-board-rows"><li class="aa-board-card" data-board-card="a">'
                      '<div class="aa-board-text"><div class="aa-board-head"><strong>A</strong></div>'
                      '<p class="aa-board-line">a</p></div><div class="aa-board-body">', fragment)
        self.assertIn('<th scope="col">項目</th>', fragment)
        self.assertIn('<span class="aa-board-pill" style="--aa-c:#c44747">高</span>', fragment)
        self.assertIn('<th scope="row" data-label="項目">A</th>', fragment)
        self.assertNotIn("grid-template-columns:repeat(auto-fit,minmax(min(100%,max(", fragment)

    def test_invalid_boards_are_rejected(self):
        card = {"id": "a", "title": "A", "lines": [{"text": "x"}]}
        fact_card = dict(card, facts={"cost": "低", "note": ""})
        cases = {
            "no cards": {"cards": []},
            "17 cards": {"cards": [dict(card, id=str(i)) for i in range(17)]},
            "duplicate id": {"cards": [card, card]},
            "no lines": {"cards": [dict(card, lines=[])]},
            "4 lines": {"cards": [dict(card, lines=[{"text": "x"}] * 4)]},
            "line tone": {"cards": [dict(card, lines=[{"text": "x", "tone": "red"}])]},
            "empty line": {"cards": [dict(card, lines=[{"text": " "}])]},
            "badge tone": {"cards": [dict(card, badge="B", badge_tone="pink")]},
            "card field": {"cards": [dict(card, color="red")]},
            "http href": {"cards": [dict(card, href="http://example.org")]},
            "cards diagram": {"cards": [dict(card, diagram={"layout": "cards", "nodes": [], "edges": []})]},
            "diagram type": {"cards": [dict(card, diagram=[])]},
            "bad strip": {"cards": [dict(card, diagram={"layout": "strip", "nodes": [], "rows": []})]},
            "facts without table": {"cards": [dict(card, facts={})]},
            "missing facts": {"table": TABLE, "cards": [card]},
            "facts columns short": {"table": TABLE, "cards": [dict(card, facts={"cost": "低"})]},
            "facts columns extra": {"table": TABLE, "cards": [dict(card, facts={"cost": "低", "note": "", "x": ""})]},
            "ordinal outside scale": {"table": TABLE, "cards": [dict(card, facts={"cost": "中", "note": ""})]},
            "scale without ordinal": {"table": {"columns": [{"key": "k", "label": "K"}], "scale": ["a", "b"]},
                                      "cards": [dict(card, facts={"k": ""})]},
            "ordinal without scale": {"table": {"columns": [{"key": "k", "label": "K", "scale": "ordinal"}]},
                                      "cards": [dict(card, facts={"k": "a"})]},
            "scale of 4": {"table": dict(TABLE, scale=["a", "b", "c", "d"]), "cards": [fact_card]},
            "duplicate scale": {"table": dict(TABLE, scale=["低", "低"]), "cards": [fact_card]},
            "column scale": {"table": {"columns": [{"key": "k", "label": "K", "scale": "nominal"}]},
                             "cards": [dict(card, facts={"k": ""})]},
            "duplicate column": {"table": {"columns": [{"key": "k", "label": "K"}, {"key": "k", "label": "L"}]},
                                 "cards": [dict(card, facts={"k": ""})]},
            "7 columns": {"table": {"columns": [{"key": str(i), "label": "K"} for i in range(7)]},
                          "cards": [card]},
            "table field": {"table": dict(TABLE, footer="x"), "cards": [fact_card]},
            "legend 9": {"legend": [{"key": str(i), "label": "L", "tone": "info", "mark": "●"} for i in range(9)]},
            "legend tone": {"legend": [{"key": "k", "label": "L", "tone": "pink", "mark": "●"}]},
            "legend mark 3": {"legend": [{"key": "k", "label": "L", "tone": "info", "mark": "abc"}]},
            "legend duplicate": {"legend": [{"key": "k", "label": "L", "tone": "info", "mark": "●"}] * 2},
            "columns 5": {"columns": 5},
            "columns bool": {"columns": True},
            "columns with rows": {"layout": "rows", "columns": 2},
            "layout": {"layout": "masonry"},
            "numbered": {"numbered": "yes"},
            "tags 9": {"tags": ["t"] * 9},
            "empty tag": {"tags": [""]},
            "footer type": {"footer": 1},
            "unknown field": {"theme": "dark"},
        }
        for name, change in cases.items():
            with self.subTest(case=name), self.assertRaises(ValueError):
                aa.figure_html(board(**change))
        self.assertEqual(len(aa._clusters("🧑‍🚀")), 2)
        aa.figure_html(board(legend=[{"key": "k", "label": "L", "tone": "info", "mark": "🧑‍🚀"}]))

    def test_static_markup_and_escaping(self):
        hostile = '<img src=x onerror=alert(1)>'
        fragment = aa.figure_html(board(
            title=hostile, caption=hostile, footer=hostile, tags=[hostile],
            legend=[{"key": "k", "label": hostile, "tone": "info", "mark": "<"}],
            table={"title": hostile, "row_label": hostile, "columns": [{"key": "k", "label": hostile}]},
            cards=[{"id": hostile, "title": hostile, "badge": hostile, "href": "https://example.org/?q=\"x\"",
                    "lines": [{"text": "**" + hostile + "**"}], "facts": {"k": hostile}}]))
        self.assertNotIn("<img", fragment)
        self.assertIn('href="https://example.org/?q=&quot;x&quot;"', fragment)
        for page in (fragment, aa.figure_html(board_spec())):
            for forbidden in ("<script", "@keyframes", "animation", "transition", "image/gif"):
                self.assertNotIn(forbidden, page)


if __name__ == "__main__":
    unittest.main()
