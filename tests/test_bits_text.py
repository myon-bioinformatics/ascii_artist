"""bits as text and ANSI: one boxed row of centred cells per bits row, spans listed below."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")


def test_template():
    assert aa.figure_text(aa.figure_template("bits")) == "\n".join([
        "Untitled bits", "Bits", "┌───┬───┐", "│ 1 │ 0 │", "└───┴───┘"])


def test_rows_spans_caption_and_tones():
    spec = aa.make_figure("bits", title="T", caption="cap", rows=[
        {"label": "addr", "cells": [{"text": "192", "tone": "info"}, {"text": "1"}, {"text": "全角"}]},
        {"cells": [{"text": "255"}, {"text": "0"}, {"text": "x"}]}],
        spans=[{"from": 1, "to": 2, "label": "net", "tone": "success"}, {"from": 3, "to": 3, "label": "host"}])
    assert aa.figure_text(spec) == "\n".join([
        "T", "addr", "┌──────┬──────┬──────┐", "│ 192  │  1   │ 全角 │", "└──────┴──────┴──────┘",
        "┌──────┬──────┬──────┐", "│ 255  │  0   │  x   │", "└──────┴──────┴──────┘",
        "1–2 net", "3 host", "cap"])
    out = aa.figure_text(spec, color=True)
    assert "\x1b[36m192\x1b[0m" in out and "1–2 \x1b[32mnet\x1b[0m" in out
    assert SGR.sub("", out) == aa.figure_text(spec)


def test_center_puts_the_odd_cell_on_the_right():
    assert aa._center("ab", 2, 5) == " ab  "
    assert aa._center("\x1b[31mab\x1b[0m", 2, 4) == " \x1b[31mab\x1b[0m "
