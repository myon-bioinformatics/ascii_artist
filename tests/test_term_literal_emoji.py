"""Emoji sequences stay one glyph in terminal text: ZWJ between graphic characters passes, other controls do not."""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

TECHNOLOGIST = "\U0001F9D1\u200d\U0001F4BB"          # person + ZWJ + laptop
FLAG = "\U0001F1EF\U0001F1F5"                          # regional indicators J + P
HEART = "\u2764\ufe0f"                                  # heart + VS16
FAMILY = "\U0001F468\u200d\U0001F469\u200d\U0001F467"
RAINBOW = "\U0001F3F3\ufe0f\u200d\U0001F308"           # VS16 then ZWJ


@pytest.mark.parametrize("glyph", (TECHNOLOGIST, FLAG, HEART, FAMILY, RAINBOW))
def test_emoji_sequences_are_kept_whole(glyph):
    assert aa._term_literal(glyph) == glyph
    assert aa._term_literal("a" + glyph + "b") == "a" + glyph + "b"


@pytest.mark.parametrize("glyph", (TECHNOLOGIST, FLAG, HEART, RAINBOW))
def test_icon_array_text_and_ansi_keep_the_sequence_as_one_glyph(glyph):
    spec = aa.make_figure("icon-array", title="T", icon=glyph, total=12, lit=11, label="L")
    expected = "\n".join(["T", glyph * 10, glyph + "·", "L — 11/12"])
    assert aa.figure_text(spec) == expected
    assert re.sub(r"\x1b\[[0-9;]*m", "", aa.figure_text(spec, color=True)) == expected
    assert aa.figure_render(spec, "text") == expected
    assert aa.figure_render(spec, "ansi") == expected
    assert aa.figure_render(spec, "ansi", color="never") == expected
    assert "\\u200d" not in aa.figure_text(spec)


@pytest.mark.parametrize("text, escaped", [
    ("\u200d" + "a", "\\u200da"),                  # at the start
    ("a" + "\u200d", "a\\u200d"),                  # at the end
    ("a \u200d b", "a \\u200d b"),                 # next to spaces
    ("a\u200d\u200db", "a\\u200d\\u200db"),        # two in a row
    ("a\u200bb", "a\\u200bb"),                     # zero-width space is still Cf
    ("a\u202eb", "a\\u202eb"),
    ("a\u2066b", "a\\u2066b"),
    ("a\u009bb", "a\\u009bb"),                     # C1 CSI
    ("a\x1bb", "a\\u001bb"),
    ("a\u2028b", "a\\u2028b"),
    ("a\u200d\u202eb", "a\\u200d\\u202eb"),        # ZWJ beside a control stays escaped
])
def test_other_controls_and_stray_zwj_are_still_escaped(text, escaped):
    assert aa._term_literal(text) == escaped


def test_term_clean_leaves_zwj_and_still_replaces_unsafe_controls():
    assert aa._term_clean(TECHNOLOGIST) == TECHNOLOGIST
    assert aa._term_clean("a\u009b\u202eb") == "a\ufffd\ufffdb"
