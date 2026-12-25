"""bento as text and ANSI (spec §28): a grid's cards in reading order with their bodies indented, a hub's centre figure
first and then its numbered cards. With this every kind in FIGURE_KINDS has a terminal renderer."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
STRIP = {"layout": "strip", "nodes": [{"id": "a", "label": "前"}, {"id": "b", "label": "後"}], "rows": [["a"], ["b"]],
         "edges": [{"source": "a", "target": "b"}]}
GRID = aa.make_figure("bento", title="格子", columns=3, cards=[
    {"id": "t", "label": "やること", "tone": "success", "col_span": 2,
     "body": {"checklist": {"sections": [{"heading": "今日", "items": [{"label": "書く", "state": "done"}]}]}}},
    {"id": "s", "label": "流れ", "body": {"diagram": STRIP}},
    {"id": "m", "label": "画面", "body": {"ui-mock": {"title": "別の題", "parts": [{"kind": "chip", "text": "x"}]}}},
    {"id": "e", "label": "空", "tone": "danger", "row_span": 2},
])
HUB = aa.make_figure("bento", title="道具", layout="hub",
                     center={"tree": {"nodes": [{"label": "根", "children": [{"label": "葉"}]}]}},
                     cards=[{"id": "a", "label": "一", "number": "01", "tone": "info", "done": True, "tag": "核"},
                            {"id": "b", "label": "二", "tone": "warning", "href": "https://example.com/b"},
                            {"id": "c", "label": "三"}])


def test_every_kind_now_draws_as_text():
    assert set(aa._FIGURE_ANSI) == set(aa.FIGURE_KINDS)
    for kind in aa.FIGURE_KINDS:
        assert aa.figure_text(aa.figure_template(kind)), kind


def test_grid_cards_in_reading_order_with_their_bodies_indented():
    assert aa.figure_text(GRID) == "\n".join([
        "格子", "", "やること", "   今日", "   ✓ 書く", "", "流れ", "   前", "    ↓", "   後", "", "画面", "   別の題",
        "   ╭─────╮", "   │     │", "   ├─────┤", "   │ (x) │", "   ╰─────╯", "", "空"])
    coloured = aa.figure_text(GRID, color=True)
    assert "\n\x1b[32mやること\x1b[0m\n" in coloured and coloured.endswith("\n\x1b[31m空\x1b[0m")
    assert SGR.sub("", coloured) == aa.figure_text(GRID)


def test_hub_centre_first_then_numbered_cards():
    assert aa.figure_text(HUB) == "\n".join([
        "道具", "", "   └─ 根", "      └─ 葉", "", "[01] 一 ✓ — 核", "二 (https://example.com/b)", "三"])
    coloured = aa.figure_text(HUB, color=True)
    assert "\x1b[36m[01]\x1b[0m 一 ✓ — 核" in coloured and "\x1b[33m二\x1b[0m (https://example.com/b)" in coloured
    assert SGR.sub("", coloured) == aa.figure_text(HUB)


def test_the_fixtures_and_a_frame_with_a_bento_draw():
    hub = aa.parse_figure((ROOT / "tests" / "fixtures" / "toolchain-hub-bento.toon").read_bytes(), input_format="toon")
    lines = aa.figure_text(hub).splitlines()
    assert lines[2] == "   ┌─ ~/studio · zsh" and lines[-1] == "[12] angr — BINARY" and "[01] REA ✓ — CORE" in lines
    grid = aa.parse_figure((ROOT / "tests" / "fixtures" / "responsive-bento-grid.toon").read_bytes(), input_format="toon")
    assert aa.figure_text(grid).split("\n\n")[1:] == [card["label"] for card in grid["data"]["cards"]]
    frames = aa.make_figure("frames", title="コマ", frames=[
        {"label": "格子", "bento": {"cards": [{"id": "a", "label": "札"}]}},
        {"label": "次", "icon-array": {"total": 2, "lit": 1, "icon": "●"}}])
    assert aa.figure_text(frames).startswith("コマ\n① 格子\n   札\n② 次\n")
