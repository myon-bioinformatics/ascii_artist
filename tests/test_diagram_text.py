"""diagram as text and ANSI (spec §28): layered and adjacency are render_diagram's text, cards a nested list with the
incoming edges above each card, strip the stages one per line with arrow lines between them."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
CARDS = aa.make_figure("diagram", title="カード", layout="cards", caption="注記", nodes=[
    {"id": "a", "label": "受付", "icon": "📥", "step": 1, "note": "最初", "tone": "info"},
    {"id": "g", "label": "まとめ", "rows": [["b", "c"], ["d"]]},
    {"id": "b", "label": "作業", "tone": "success"},
    {"id": "c", "label": "作業"},
    {"id": "d", "label": "確認\u202e"},
], rows=[["a"], ["g"]], edges=[
    {"source": "a", "target": "b", "label": "渡す", "tone": "warning"},
    {"source": "a", "target": "c", "style": "dashed"},
    {"source": "b", "target": "d"}])
STRIP = aa.make_figure("diagram", title="細長", layout="strip", caption="作者の値", nodes=[
    {"id": "s", "label": "開始", "icon": "▶", "note": "入口"},
    {"id": "q", "label": "判定", "shape": "decision", "tone": "warning", "active": True},
    {"id": "w", "label": "壁", "shape": "barrier", "tone": "danger"},
    {"id": "c", "label": "小", "shape": "chip", "chosen": True},
    {"id": "m", "label": "量", "shape": "meter", "value": 0, "threshold": 100, "tone": "success"},
    {"id": "n", "label": "量", "shape": "meter", "value": 55, "display": "55点 可", "tone": "info"},
    {"id": "e", "label": "終", "items": ["一", "二"]},
    {"id": "z", "label": "孤立"},
], rows=[["s"], ["q", "w", "c"], ["m", "n"], ["e"], ["z"]],
   boxes=[{"label": "囲み", "members": ["q", "c"], "tone": "accent"}],
   edges=[{"source": "s", "target": "q", "style": "dashed", "label": "行く", "tone": "info"},
          {"source": "s", "target": "w"},
          {"source": "q", "target": "m"},
          {"source": "m", "target": "e"},
          {"source": "e", "target": "s", "return": True, "limit": 3, "tone": "danger"},
          {"source": "s", "target": "e", "skip": True, "label": "飛ばす"},
          {"source": "n", "target": "s", "return": True}])


def test_cards_are_a_nested_list_with_incoming_edges_above_each_card():
    assert aa.figure_text(CARDS) == (
        "カード\n1. 📥 受付\n   最初\n\nまとめ\n   受付 · 渡す ↓\n   作業 [b]\n   受付 ⇣\n   作業 [c]\n\n"
        "   作業 [b] ↓\n   確認\\u202e\n注記")
    coloured = aa.figure_text(CARDS, color=True)
    assert "1. 📥 \x1b[36m受付\x1b[0m" in coloured and "\x1b[33m受付 · 渡す ↓\x1b[0m" in coloured
    assert "\x1b[32m作業 [b]\x1b[0m" in coloured and SGR.sub("", coloured) == aa.figure_text(CARDS)


def test_strip_stages_arrows_boxes_meters_and_rails():
    assert aa.figure_text(STRIP) == (
        "細長\n▶ 開始\n   入口\n ⇣ 行く\n┌ 囲み\n│ ▶ ◇ 判定\n│ (✓ 小)\n└\n▧ 壁\n ↓\n"
        "量 0% [░░░░░░░░░░░░░░░░░░░┃]（しきい値 100%）\n量 55点 可 [███████████░░░░░░░░░]\n ↓\n"
        "終\n   ◇ 一\n   ◇ 二\n ↓\n孤立\n↺ 終 → 開始 · 上限 3回\n↷ 飛ばす\n↺ 量 [n] → 開始\n作者の値")
    coloured = aa.figure_text(STRIP, color=True)
    for piece in (" \x1b[36m⇣ 行く\x1b[0m", "\x1b[35m┌ 囲み\x1b[0m", "\x1b[35m└\x1b[0m", "│ \x1b[33m▶ ◇ 判定\x1b[0m",
                  "\x1b[31m▧ 壁\x1b[0m", "\x1b[32m量\x1b[0m 0% [░", "[\x1b[36m███████████\x1b[0m░",
                  "\x1b[31m↺ 終 → 開始 · 上限 3回\x1b[0m"):
        assert piece in coloured, piece
    assert SGR.sub("", coloured) == aa.figure_text(STRIP)


def test_layered_and_adjacency_are_render_diagrams_text_under_the_title():
    value = aa.from_dict({"nodes": [{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                          "edges": [{"source": "a", "target": "b"}]})
    for layout in ("layered", "adjacency"):
        for charset in ("unicode", "ascii"):
            spec = aa.make_figure("diagram", title="L", nodes=[{"id": "a", "label": "A"}, {"id": "b", "label": "B"}],
                                  edges=[{"source": "a", "target": "b"}], charset=charset, layout=layout)
            assert aa.figure_text(spec) == "L\n" + aa.render_diagram(value, charset=charset, layout=layout)
            assert aa.figure_text(spec, color=True) == aa.figure_text(spec)


def test_every_diagram_fixture_draws_and_ansi_only_adds_colour():
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            spec = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue
        if spec["kind"] != "diagram":
            continue
        text = aa.figure_text(spec)
        assert text.splitlines()[0] == spec["data"]["title"], path.name
        assert SGR.sub("", aa.figure_text(spec, color=True)) == text, path.name
        assert aa.figure_render(spec, "text") == text and "\x1b" not in text


def test_strips_inside_boards_frames_and_terminals_draw_untitled():
    board = aa.parse_figure((ROOT / "tests" / "fixtures" / "agent-pattern-board.toon").read_bytes(), input_format="toon")
    lines = aa.figure_text(board).splitlines()
    assert lines[lines.index("[Single] 単一実行") + 3:][:3] == ["  🤖 担当", "   ↓", "  ✓ 完了"]
    frames = aa.parse_figure((ROOT / "tests" / "fixtures" / "context-compaction-frames.toon").read_bytes(), input_format="toon")
    assert "③ 圧縮\n   履歴\n    ↓ 圧縮\n   要約\n" in aa.figure_text(frames)
    window = aa.parse_figure((ROOT / "tests" / "fixtures" / "advisor-session-terminal.toon").read_bytes(), input_format="toon")
    assert aa.figure_text(window).splitlines()[2].startswith(" which file 0.64 split [")


def test_a_board_card_draws_its_ui_mock_untitled_too():
    spec = aa.make_figure("card-board", title="盤", cards=[
        {"id": "a", "title": "A", "lines": [{"text": "一行"}], "ui-mock": {"parts": [{"kind": "text", "text": "x"}]}}])
    assert aa.figure_text(spec) == "盤\n\nA\n  一行\n  ╭───╮\n  │   │\n  ├───┤\n  │ x │\n  ╰───╯"
