"""grid as ANSI: grid_text's characters painted in each cell's own #RRGGBB; text stays grid_text byte for byte."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
ITEMS = [{"value": 0, "char": ".", "color": "#eeeeee"}, {"value": 1, "char": "#", "color": "#27865e", "glyph": "■"}]


def grid(**fields):
    return aa.make_figure("grid", **{"matrix": [[0, 1], [1, 0]], "items": ITEMS, **fields})


def test_text_and_never_are_grid_text():
    spec = grid()
    plain = aa.grid_text(aa.validate_figure(spec)["data"])
    assert plain == ".■\n■."
    assert aa.figure_text(spec) == aa.figure_render(spec, "text") == plain
    assert aa.figure_render(spec, "ansi", color="never") == plain
    assert aa.figure_render(spec, "ansi", color="auto", env={}) == plain


def test_ansi_paints_each_cell_in_its_items_colour():
    spec = grid()
    out = aa.figure_text(spec, color=True)
    assert out == "\x1b[97m.\x1b[0m\x1b[32m■\x1b[0m\n\x1b[32m■\x1b[0m\x1b[97m.\x1b[0m"
    assert aa.figure_render(spec, "ansi") == out
    assert SGR.sub("", out) == aa.figure_text(spec)
    assert "\x1b[38;2;39;134;94m■" in aa.figure_render(spec, "ansi", color_depth="truecolor")
    assert f"\x1b[38;5;{aa._xterm_256('#27865e')}m■" in aa.figure_render(spec, "ansi", color_depth="256")


def test_blocks_paint_the_background():
    spec = grid(cell_style="blocks")
    assert "\x1b[42m■\x1b[0m" in aa.figure_text(spec, color=True)
    assert "\x1b[48;2;39;134;94m■" in aa.figure_render(spec, "ansi", color_depth="truecolor")
    assert "\x1b[48;5;" in aa.figure_render(spec, "ansi", color_depth="256")


def test_numeric_grids_use_the_colors_matrix_or_stay_plain():
    plain = aa.make_figure("grid", matrix=[[1, 22], [333, 4]])
    assert aa.figure_text(plain, color=True) == aa.figure_text(plain) == "  1 22\n333  4"
    coloured = aa.make_figure("grid", matrix=[[1, 22], [333, 4]],
                              colors=[["#c0392b", "#2980b9"], ["#f1c40f", "#8e44ad"]])
    out = aa.figure_text(coloured, color=True)
    assert out == "\x1b[31m  1\x1b[0m \x1b[34m22\x1b[0m\n\x1b[33m333\x1b[0m \x1b[35m 4\x1b[0m"
    assert SGR.sub("", out) == aa.figure_text(coloured)


@pytest.mark.parametrize("color, code", [
    ("#c0392b", 31), ("#ff0055", 31), ("#e67e22", 33), ("#f1c40f", 33), ("#27865e", 32), ("#16a085", 36),
    ("#2980b9", 34), ("#8e44ad", 35), ("#ffffff", 97), ("#eeeeee", 97), ("#bbbbbb", 37), ("#777777", 90),
    ("#000000", 90), ("#0a0000", 90),
])
def test_16_colours_follow_the_hue_and_greys_the_lightness(color, code):
    assert aa._hex_16(tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))) == code
    assert aa._hex_sgr(color, "16") == str(code)
    assert aa._hex_sgr(color, "16", background=True) == str(code + 10)


def test_grid_is_a_text_kind_and_the_error_message_keeps_its_wording(monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    assert "grid" in aa._TEXT_KINDS and aa._TERM_EXTRAS["grid"] == ("paint",)
    with pytest.raises(ValueError, match=r"^figure text requires a grid or one of card-board, .*icon-array, frames"):
        aa.figure_text(aa.figure_template("diagram"))
