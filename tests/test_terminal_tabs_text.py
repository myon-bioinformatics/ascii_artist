"""figure_text writes a terminal's tabs as a row under the title; the active tab carries a text marker."""
import re

import ascii_artist as aa

ESCAPE = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
TABS = [{"label": "Mobile", "active": False}, {"label": "Tablet", "active": False},
        {"label": "Laptop", "active": True}, {"label": "Desktop", "active": False}]
FRAMES = [{"label": "320", "lines": ["1 col"]},
          {"label": "940", "lines": [{"text": "3 cols", "strong": True}, {"text": "ok", "tone": "success"}]}]


def window(**data):
    base = {"title": "端末の幅", "log": [{"time": "10:00:00", "actor": "view", "text": "940px", "tone": "info"}]}
    base.update(data)
    return aa.make_figure("terminal", **base)


def test_tabs_change_the_text_and_ansi_output():
    plain, tabbed = window(), window(tabs=TABS)
    assert aa.figure_text(plain) == "┌─ 端末の幅\n10:00:00  view  940px\n└─"
    assert aa.figure_text(tabbed) == "┌─ 端末の幅\n[Mobile] [Tablet] [*Laptop*] [Desktop]\n10:00:00  view  940px\n└─"
    assert aa.figure_text(plain, color=True) == "┌─ 端末の幅\n10:00:00  \x1b[36mview\x1b[0m  940px\n└─"
    assert aa.figure_text(tabbed, color=True) == (
        "┌─ 端末の幅\n[Mobile] [Tablet] [*\x1b[1mLaptop\x1b[22m*] [Desktop]\n10:00:00  \x1b[36mview\x1b[0m  940px\n└─")
    assert aa.figure_text(tabbed) != aa.figure_text(plain)
    assert aa.figure_text(tabbed, color=True) != aa.figure_text(plain, color=True)


def test_the_tab_row_sits_between_the_title_and_the_command():
    text = aa.figure_text(window(tabs=TABS[:1] + [{"label": "Laptop", "active": True}], command="ls"))
    assert text.splitlines()[:3] == ["┌─ 端末の幅", "[Mobile] [*Laptop*]", "$ ls"]
    single = aa.figure_text(window(tabs=[{"label": "Only", "active": True}]))
    assert single.splitlines()[1] == "[*Only*]"


def test_tab_labels_cannot_write_escapes_or_reorder_lines():
    tabs = [{"label": "a\u202eb", "active": False}, {"label": "c\u200bd", "active": True}]
    for color in (False, True):
        text = aa.figure_text(window(tabs=tabs), color=color)
        assert not ESCAPE.search(text.replace("\x1b[1m", "").replace("\x1b[22m", "").replace("\x1b[36m", "")
                                 .replace("\x1b[0m", ""))
        assert "\u202e" not in text and "\u200b" not in text
        assert "[a\\u202eb] [" in text and "c\\u200bd" in text


def test_tabs_and_stepped_frames_together_in_html_and_text():
    spec = window(tabs=TABS, frames=FRAMES)
    html = aa.figure_html(spec)
    assert '<span class="aa-tabs"><span>Mobile</span><span>Tablet</span><span aria-current="true">Laptop</span>' \
           '<span>Desktop</span></span>' in html
    assert html.count('type="radio"') == 2
    assert "<strong>3 cols</strong>" in html
    text = aa.figure_text(spec)
    assert text == "┌─ 端末の幅\n[Mobile] [Tablet] [*Laptop*] [Desktop]\n── 320 ──\n1 col\n── 940 ──\n3 cols\nok\n" \
                   "10:00:00  view  940px\n└─"
    ansi = aa.figure_text(spec, color=True)
    assert ansi.splitlines()[1] == "[Mobile] [Tablet] [*\x1b[1mLaptop\x1b[22m*] [Desktop]"
    assert "\x1b[1m3 cols\x1b[22m" in ansi and "\x1b[32mok\x1b[0m" in ansi
    without = aa.figure_text(window(frames=FRAMES))
    assert without.splitlines()[1] == "── 320 ──"
