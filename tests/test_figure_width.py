"""figure_render(width=...) for text and ansi (spec §24.3, Ren's decisions 6 and 7): off by default; flow boxes its
cards and axis stretches its track to the width; nested figures get the width less their indent."""
import io
import json
import os
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")
FLOW = aa.make_figure("flow", title="レビューの流れ（とても長い題名がここに入ります）", sources_label="入力",
                      sources=[{"title": "Issue", "note": "利用者の報告"}],
                      steps=[{"title": "再現する", "note": ""},
                             {"title": "直す patch を書いて テストを足す", "note": "変更した行はすべてテストで実行する。"}])


def axis(**data):
    spec = aa.figure_template("axis")
    spec["data"].update(data)
    return aa.validate_figure(spec)


def fits(text, width):
    return all(aa._cell_width(line) <= width for line in SGR.sub("", text).split("\n"))


def test_without_width_nothing_moves():
    for spec in (FLOW, axis(), aa.figure_template("tree")):
        assert aa.figure_render(spec, "text") == aa.figure_render(spec, "text", width=None) == aa.figure_text(spec)
        assert aa.figure_text(spec, width=None) == aa.figure_text(spec)


def test_flow_cards_are_boxed_and_wrap_inside():
    assert aa.figure_render(FLOW, "text", width=30).split("\n") == [
        "レビューの流れ（とても長い題名", "がここに入ります）", "入力",
        "╭────────────────────────────╮", "│ • Issue                    │", "│   利用者の報告             │",
        "╰────────────────────────────╯", " ↓",
        "╭────────────────────────────╮", "│ 1. 再現する                │", "╰────────────────────────────╯", " ↓",
        "╭────────────────────────────╮", "│ 2. 直す patch を書いて     │", "│    テストを足す            │",
        "│    変更した行はすべてテス  │", "│    トで実行する。          │", "╰────────────────────────────╯"]
    wide = aa.figure_render(FLOW, "text", width=80).split("\n")
    assert wide[2] == "╭" + "─" * 41 + "╮" and "│ 2. 直す patch を書いて テストを足す     │" in wide
    both = aa.make_figure("flow", title="T", sources_label="S", sources=[{"title": "a", "note": ""}],
                          steps=[{"title": "b", "note": ""}], connector="both")
    assert aa.figure_text(both, width=20).split("\n") == ["T", "S", "╭──────╮", "│ • a  │", "╰──────╯", " ↕",
                                                         "╭──────╮", "│ 1. b │", "╰──────╯"]
    for width in range(20, 81):
        assert fits(aa.figure_render(FLOW, "ansi", width=width), width)
        assert SGR.sub("", aa.figure_render(FLOW, "ansi", width=width)) == aa.figure_render(FLOW, "text", width=width)


def test_axis_track_fills_the_width_and_unlabelled_markers_are_not_listed():
    assert aa.figure_render(axis(), "text", width=60).split("\n") == [
        "Untitled axis",
        "Values  ──────────────────────────▲─────────────────────────",
        "        ├────────────────┼────────────────┼────────────────┤",
        "        0             33.3333          66.6667           100"]
    assert aa.figure_render(axis(), "text", width=20).split("\n") == [
        "Untitled axis", "Values  ──────▲─────", "        ├───┼──┼───┤", "        0  33.3333", "        66.6667  100"]


def test_axis_long_labels_go_above_their_track_and_the_rest_wraps():
    spec = axis(title="とても長い題名の数直線の図", caption="注: 値はすべて実測した数字そのままです",
                rows=[{"label": "とても長い行のラベル", "segments": [{"from": 10, "to": 60, "tone": "success"}],
                       "markers": [{"value": 100, "label": "上限に置いた印の長い説明", "symbol": "cross",
                                    "tone": "danger"},
                                   {"value": 30, "label": "", "symbol": "dot", "tone": "neutral"}]}],
                regions=[{"from": 99, "to": 100, "label": "端の区間の長い名前", "tone": "warning"},
                         {"from": 0, "to": 20, "label": "a", "tone": "info"}],
                legend=[{"label": "成功", "tone": "success"}, {"label": "失敗", "tone": "danger"},
                        {"label": "とても長い凡例の説明がここに入る", "tone": "neutral"},
                        {"label": "警告", "tone": "warning"}])
    assert aa.figure_render(spec, "text", width=20).split("\n") == [
        "とても長い題名の数直", "線の図",
        "                  []", "端の区間の長い名前",
        "[┄┄┄]  a",
        "とても長い行のラベル", "──●═══▲════●───────✕",
        "✕ 100 上限に置いた印", "      の長い説明",
        "├─────┼──────┼─────┤", "0  33.3333  66.6667", "100",
        "■ 成功   ■ 失敗", "■ とても長い凡例の説", "  明がここに入る", "■ 警告",
        "注:", "値はすべて実測した数", "字そのままです"]
    for width in (20, 24, 33, 40, 80, 120):
        assert fits(aa.figure_render(spec, "ansi", width=width, color="always", color_depth="truecolor", env={}), width)
    wide = aa.figure_render(spec, "text", width=80).split("\n")
    assert wide[4].startswith("とても長い行のラベル  ──") and wide[5] == " " * 22 + "✕ 100 上限に置いた印の長い説明"
    assert not any(" 30 " in line for line in wide)


def test_nested_figures_get_the_width_less_their_indent():
    panel = aa.make_figure("panel", title="P", figures=[axis(), FLOW])
    lines = aa.figure_render(panel, "text", width=24).split("\n")
    assert lines[3:5] == ["   Values  ──────▲──────", "           ├───┼───┼───┤"]
    assert fits("\n".join(lines), 24) and "   ╭" + "─" * 19 + "╮" in lines


@pytest.mark.parametrize("width, error", [("80", TypeError), (True, TypeError), (40.0, TypeError), ("auto", TypeError),
                                          (19, ValueError), (241, ValueError)])
def test_figure_text_width_is_checked(width, error):
    with pytest.raises(error):
        aa.figure_text(FLOW, width=width)


def test_width_is_for_text_and_ansi_and_auto_reads_columns_or_the_tty():
    with pytest.raises(ValueError, match="text and ansi targets only"):
        aa.figure_render(FLOW, "html", width=40)
    with pytest.raises(ValueError, match="width='auto'"):
        aa.figure_render(FLOW, "text", env={})
    boxed = {w: aa.figure_render(FLOW, "text", width=w) for w in (20, 50, 80, 240)}
    for columns, width in (("50", 50), ("500", 240), ("5", 20), ("abc", 80), ("0", 80), ("٥٠", 80), ("", 80),
                           ("9" * 5000, 240), ("0" * 5000 + "50", 50), ("0" * 5000, 80)):
        assert aa.figure_render(FLOW, "text", width="auto", env={"COLUMNS": columns}) == boxed[width]
        assert SGR.sub("", aa.figure_render(FLOW, "ansi", width="auto", env={"COLUMNS": columns},
                                            color="always")) == boxed[width]

    class Tty(io.StringIO):
        def __init__(self, fd):
            super().__init__()
            self.fd = fd

        def isatty(self):
            return True

        def fileno(self):
            if self.fd is None:
                raise io.UnsupportedOperation("no fileno")
            return self.fd

    read, write = os.pipe()
    try:
        assert aa.figure_render(FLOW, "text", width="auto", env={}, stream=Tty(write)) == boxed[80]
    finally:
        os.close(read)
        os.close(write)
    assert aa.figure_render(FLOW, "text", width="auto", env={}, stream=Tty(None)) == boxed[80]
    assert aa._term_width({}, io.StringIO()) == 80


@pytest.fixture
def run(monkeypatch, capsys):
    for name in ("NO_COLOR", "FORCE_COLOR", "COLORTERM"):
        monkeypatch.delenv(name, raising=False)

    def call(argv):
        try:
            rc = aa.main(argv)
        except SystemExit as exc:
            rc = exc.code
        return (rc, *capsys.readouterr())
    return call


def test_cli_width(run, tmp_path, monkeypatch):
    source = tmp_path / "flow.json"
    source.write_text(json.dumps(FLOW), encoding="utf-8")
    assert run(["figure", str(source), "--format", "text", "--width", "30"])[:2] == (
        0, aa.figure_render(FLOW, "text", width=30) + "\n")
    rc, out, _ = run(["figure", str(source), "--format", "ansi", "--width", "30"])
    assert rc == 0 and out == aa.figure_render(FLOW, "ansi", width=30, color="always", color_depth="16") + "\n"
    monkeypatch.setenv("COLUMNS", "44")
    assert run(["figure", str(source), "--to", "text", "--width", "auto"])[1] == aa.figure_text(FLOW, width=44) + "\n"
    assert run(["figure", str(source), "--format", "text"])[1] == aa.figure_text(FLOW) + "\n"
    for argv, message in ((["--width", "abc"], "whole number"), (["--width", "-3"], "whole number"),
                          (["--width", "10", "--format", "text"], "20..240"),
                          (["--width", "40"], "--width applies to --format ansi or text only")):
        rc, out, err = run(["figure", str(source), *argv])
        assert rc == 2 and out == "" and message in err


def test_wrapping_keeps_glyphs_whole_and_cuts_nothing():
    technologist, flag = "\U0001F9D1\u200d\U0001F4BB", "\U0001F1EF\U0001F1F5"
    assert aa._cell_clusters("e\u0301" + technologist + flag + "\u2764\ufe0f") == ["e\u0301", technologist, flag,
                                                                                   "\u2764\ufe0f"]
    assert aa._wrap_cells(technologist * 3, 5) == [technologist * 2, technologist]
    assert aa._wrap_cells("ab cd ef", 5) == ["ab cd", "ef"]
    assert aa._wrap_cells("ab cdefgh", 5) == ["ab", "cdefg", "h"]
    assert aa._wrap_cells("abcdefg", 3) == ["abc", "def", "g"]
    assert aa._wrap_cells("abc   d", 3) == ["abc", "  d"]
    assert aa._hang("1. ", "書いて足す", 7) == ["1. 書い", "   て足", "   す"]
