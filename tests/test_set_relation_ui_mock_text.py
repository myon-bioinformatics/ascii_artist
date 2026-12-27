"""set-relation and ui-mock as text and ANSI (spec §28): the relation's picture, formula and names; the mock as a box
sized to its widest part."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

SGR = re.compile(r"\x1b\[[0-9;]*m")


def relation(name, **extra):
    return aa.make_figure("set-relation", title="集合", a="甲", b="乙", relation=name, **extra)


def test_every_relation_has_a_picture_its_formula_and_both_names():
    assert aa.figure_text(relation("intersects", caption="注")) == (
        "集合\n╭─────╮\n│ A ╭─┼───╮\n╰───┼─╯ B │\n    ╰─────╯\nA ∩ B ≠ ∅\nA: 甲 / B: 乙\n注")
    assert aa.figure_text(relation("disjoint")) == (
        "集合\n╭─────╮   ╭─────╮\n│  A  │   │  B  │\n╰─────╯   ╰─────╯\nA ∩ B = ∅\nA: 甲 / B: 乙")
    assert aa.figure_text(relation("proper_subset")).splitlines()[2:4] == ["│ B ╭─────╮ │", "│   │  A  │ │"]
    assert aa.figure_text(relation("equal")).splitlines()[1:5] == ["╭───────╮", "│ A = B │", "╰───────╯", "A = B"]
    for name, (_, formula) in aa._SET_RELATIONS.items():
        lines = aa.figure_text(relation(name)).splitlines()
        assert formula in lines and lines[-1] == "A: 甲 / B: 乙", name
        art = aa._SET_TEXT_ART[name]
        assert lines[1:1 + len(art)] == list(art) and "".join(art).count("A") == "".join(art).count("B") == 1, name


def test_relation_letters_take_the_svg_colours():
    coloured = aa.figure_text(relation("overlap"), color=True)
    assert "│ \x1b[36mA\x1b[0m ╭─┼───╮" in coloured and "╰───┼─╯ \x1b[32mB\x1b[0m │" in coloured
    assert "\x1b[36mA\x1b[0m: 甲 / \x1b[32mB\x1b[0m: 乙" in coloured
    assert SGR.sub("", coloured) == aa.figure_text(relation("overlap"))


MOCK = aa.make_figure("ui-mock", title="模型", chrome="window", window_title="設定\u202e", parts=[
    {"kind": "text", "text": "説明"},
    {"kind": "bubble", "text": "左"},
    {"kind": "bubble", "text": "右の吹き出し", "side": "right"},
    {"kind": "input", "text": "入力", "icon": "🔍"},
    {"kind": "input"},
    {"kind": "buttons", "items": [{"label": "やめる"}, {"label": "許可", "tone": "success", "mark": "cursor"}]},
    {"kind": "menu", "items": ["一", "二", "三"], "selected": 2},
    {"kind": "menu", "items": ["既定"]},
    {"kind": "lines", "count": 2},
])
MORE = aa.make_figure("ui-mock", title="続き", chrome="window", parts=[
    {"kind": "checklist", "items": [{"text": "済み", "checked": True}, {"text": "未"}]},
    {"kind": "image", "text": "図"},
    {"kind": "image", "broken": True},
    {"kind": "chip", "text": "↺ 戻す"},
])


def boxed(spec):
    """The mock's lines after its title, checked to be one box of equal width; returns (lines, inner rows)."""
    lines = aa.figure_text(spec).splitlines()[1:]
    width = aa.display_width(lines[0])
    assert lines[0] == "╭" + "─" * (width - 2) + "╮" and lines[-1] == "╰" + "─" * (width - 2) + "╯"
    assert all(aa.display_width(line) == width for line in lines), lines
    return lines, [line[2:-2] for line in lines[1:-1]]


def test_a_window_mock_is_a_box_with_its_title_bar_and_every_part():
    assert aa.figure_text(MOCK).splitlines()[0] == "模型"
    lines, rows = boxed(MOCK)
    assert rows[0].rstrip() == "設定\\u202e" and lines[2] == "├" + "─" * (aa.display_width(lines[0]) - 2) + "┤"
    body = rows[2:]
    assert body[2] == " " * (len(body[2]) - len("「右の吹き出し」")) + "「右の吹き出し」"
    assert [row.rstrip() for row in body[:2] + body[3:]] == [
        "説明", "「左」", "[ 🔍 入力 ]", "[  ]", "[やめる] [▶ 許可]", "二 ▾", "    一", "  ✓ 二", "    三", "既定 ▾",
        "    既定", "────────────", "────────────"]
    _, rows = boxed(MORE)
    assert rows[0] == " " * len(rows[0]) and [row.rstrip() for row in rows[2:]] == [
        "☑ 済み", "☐ 未", "[▨] 図", "[✕]", "(↺ 戻す)"]


def test_mock_colour_is_the_button_tone_and_faint_lines():
    coloured = aa.figure_text(MOCK, color=True)
    assert "[やめる] \x1b[32m[▶ 許可]\x1b[0m" in coloured and "\x1b[2m────────────\x1b[22m" in coloured
    assert SGR.sub("", coloured) == aa.figure_text(MOCK)


def test_note_and_plain_chromes_have_their_own_box_and_no_title_bar():
    for chrome, top, side in (("note", "┌────────┐", "│"), ("plain", "┌╌╌╌╌╌╌╌╌┐", "╎")):
        spec = aa.make_figure("ui-mock", title="付箋", chrome=chrome, parts=[{"kind": "text", "text": "メモ書"}])
        lines = aa.figure_text(spec).splitlines()
        assert lines[1] == top and lines[2] == side + " メモ書 " + side and len(lines) == 4, chrome


def test_the_fixture_and_a_frame_with_a_mock_draw():
    spec = aa.parse_figure((ROOT / "tests" / "fixtures" / "permission-check-ui-mock.toon").read_bytes(), input_format="toon")
    lines = aa.figure_text(spec).splitlines()
    assert lines[0] == spec["data"]["title"] and "│ [やめる] [▶ 許可]" in "\n".join(lines)
    frames = aa.make_figure("frames", title="コマ", frames=[{"label": "画面", "ui-mock": {"parts": [{"kind": "chip", "text": "x"}]}},
                                                          {"label": "次", "icon-array": {"total": 2, "lit": 1, "icon": "●"}}])
    assert aa.figure_text(frames).startswith("コマ\n① 画面\n   ╭─────╮\n   │     │\n   ├─────┤\n   │ (x) │\n   ╰─────╯\n② 次\n")


def test_chips_next_to_each_other_share_a_row_and_wrap():
    chip = lambda text: {"kind": "chip", "text": text}   # noqa: E731
    spec = aa.make_figure("ui-mock", title="札", parts=[
        chip("一"), chip("二"), {"kind": "text", "text": "間"}, chip("三"), *[chip("長" * 7)] * 3])
    _, rows = boxed(spec)
    assert [row.rstrip() for row in rows[2:]] == ["(一) (二)", "間", "(三) (" + "長" * 7 + ")", "(" + "長" * 7 + ")", "(" + "長" * 7 + ")"]   # 32 cells, no more
    body = aa.figure_html(spec).split("</style>")[1]
    assert body.count('<div class="aa-mock-chips">') == 2
    assert '<div class="aa-mock-chips"><span class="aa-mock-chip">一</span><span class="aa-mock-chip">二</span></div><p>間</p>' in body
    assert ".aa-mock-chips{display:flex;flex-wrap:wrap" in aa.figure_html(spec)


def test_an_empty_required_text_is_refused_not_drawn():
    for part in ({"kind": "text", "text": ""}, {"kind": "chip", "text": ""}, {"kind": "card", "title": ""},
                 {"kind": "statusbar", "time": ""}, {"kind": "fab", "icon": ""}, {"kind": "field", "label": ""}):
        try:
            aa.make_figure("ui-mock", title="t", parts=[part])
        except ValueError as refused:
            assert str(refused).startswith("ui-mock " + part["kind"] + " needs "), refused
        else:
            raise AssertionError(part)
    assert aa.figure_text(aa.make_figure("ui-mock", title="t", parts=[{"kind": "input", "text": ""}]))
