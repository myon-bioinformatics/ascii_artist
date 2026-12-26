"""Terminal figures and render_table measure emoji as two cells (spec §24.3 _cell_width); display_width and the box
and diagram text that use it stay as they were."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

FRAME = "\U0001F5BC"                                     # pictograph without default emoji presentation
LOCK = "\U0001F512"                                      # east-asian wide pictograph
HEART = "\u2764\ufe0f"                                    # VS16
TECHNOLOGIST = "\U0001F9D1\u200d\U0001F4BB"               # ZWJ sequence
FAMILY = "\U0001F468\u200d\U0001F469\u200d\U0001F467"
RAINBOW = "\U0001F3F3\ufe0f\u200d\U0001F308"              # VS16, then ZWJ
THUMB = "\U0001F44D\U0001F3FD"                            # skin-tone modifier
FLAG = "\U0001F1EF\U0001F1F5"                             # regional indicators J + P
KEYCAP = "1\ufe0f\u20e3"


@pytest.mark.parametrize(("text", "cells"), [
    (FRAME, 2), (LOCK, 2), (HEART, 2), (TECHNOLOGIST, 2), (FAMILY, 2), (RAINBOW, 2), (THUMB, 2), (FLAG, 2),
    ("界\u200dA", 3), (LOCK + "\u200dA", 3), ("界\u200d" + LOCK, 4),
    ("\U0001F9D1\u200d\u2695\ufe0f", 2),
    (KEYCAP, 2), ("日本", 4), ("e\u0301", 1), ("①─", 2), ("a\u200db", 2), ("\u200d" + LOCK, 2), ("\ufe0f", 0),
    ("\U0001F3FD", 2), ("\U0001F1EF", 2), (FLAG + "\U0001F1EF", 4), ("x\U0001F1EFy", 4), (FRAME + " 見本", 7),
])
def test_cell_width(text, cells):
    assert aa._cell_width(text) == cells


def test_display_width_is_unchanged():
    assert [aa.display_width(text) for text in (FRAME, HEART, TECHNOLOGIST, FLAG)] == [1, 1, 4, 2]
    assert aa.generate_box(FRAME, style="ascii") == "+---+\n| " + FRAME + " |\n+---+"


def test_render_table_closes_emoji_rows():
    gear = "\u2699\ufe0f"
    table = aa.render_table([["render", "描く " + gear + " --out"], [FRAME + " image", "画像"], [THUMB + FAMILY, FLAG]],
                            headers=["コマンド", "説明"], style="single")
    lines = table.splitlines()
    boxed(lines)
    assert lines[1] == "│ コマンド │     説明      │"
    assert lines[4] == "│ " + FRAME + " image │ 画像          │"
    assert aa.render_table([["りんご", "x"]], headers=["名前", "c"]) == "\n".join(
        ["+--------+---+", "|  名前  | c |", "+--------+---+", "| りんご | x |", "+--------+---+"])


def boxed(lines):
    assert len({aa._cell_width(line) for line in lines}) == 1, lines


def test_ui_mock_box_closes_after_an_emoji():
    spec = aa.parse_figure((ROOT / "tests" / "fixtures" / "permission-check-ui-mock.toon").read_bytes(), input_format="toon")
    lines = aa.figure_text(spec).splitlines()
    assert "│ [ " + FRAME + " 見本.png を添付 ] │" in lines
    boxed(lines[1:])
    mock = aa.make_figure("ui-mock", title=HEART + " 窓", parts=[{"kind": "chip", "text": TECHNOLOGIST + FLAG}])
    boxed(aa.figure_text(mock).splitlines()[1:])


def test_bits_cells_and_axis_gutter_count_emoji_as_two():
    bits = aa.make_figure("bits", title="B", columns=2,
                          rows=[{"label": "", "cells": [{"text": LOCK + HEART}, {"text": "ab"}]}])
    lines = aa.figure_text(bits).splitlines()
    assert lines[1:] == ["┌──────┬──────┐", "│ " + LOCK + HEART + " │  ab  │", "└──────┴──────┘"]
    axis = aa.figure_template("axis")
    mark = [{"value": 50, "label": "", "symbol": "dot", "tone": "neutral"}]
    axis["data"]["rows"] = [{"label": FRAME, "segments": [], "markers": mark},
                            {"label": "abc", "segments": [], "markers": mark}]
    rows = aa.figure_text(axis).splitlines()[1:3]
    assert rows[0].index("─") == 4 and rows[1].startswith("abc  ─")
