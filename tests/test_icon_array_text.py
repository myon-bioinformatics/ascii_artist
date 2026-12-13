"""icon-array as text and ANSI: ten glyphs a row, unlit ones a middle dot, and a lit/total count line."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402


def test_rows_of_ten_with_the_count_label_and_caption():
    spec = aa.make_figure("icon-array", title="喜んでいる人", icon="🧑", total=23, lit=12, label="12体", caption="途中")
    assert aa.figure_text(spec) == "\n".join([
        "喜んでいる人", "🧑" * 10, "🧑🧑" + "·" * 8, "···", "12体 — 12/23", "途中"])


def test_without_a_label_the_count_stands_alone_and_all_lit_has_no_dots():
    spec = aa.make_figure("icon-array", title="T", icon="●", total=3)
    assert aa.figure_text(spec) == "T\n●●●\n3/3"
    assert aa.figure_text(aa.make_figure("icon-array", title="T", icon="●", total=2, lit=0)) == "T\n··\n0/2"


def test_ansi_writes_the_same_words_and_authored_controls_are_escaped():
    spec = aa.make_figure("icon-array", title="T\u202e", icon="★", total=12, lit=5, label="五")
    plain = aa.figure_text(spec)
    assert "\\u202e" in plain and "\u202e" not in plain
    assert re.sub(r"\x1b\[[0-9;]*m", "", aa.figure_text(spec, color=True)) == plain
    assert aa.figure_render(spec, "text") == plain


def test_icon_array_is_a_text_kind():
    assert "icon-array" in aa._FIGURE_ANSI
    assert aa._TEXT_KINDS[-1] == "icon-array"
