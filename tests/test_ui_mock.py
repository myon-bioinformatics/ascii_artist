"""ui-mock figure: a small static screen mock (window, note or plain) built from drawn parts, never real controls."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
CONTROLS = re.compile(r"<(button|input|select|textarea|img)\b|tabindex", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure_json((ROOT / "tests" / "fixtures" / "permission-check-ui-mock.json").read_bytes())


def mock(parts=None, **data):
    base = {"title": "模型", "parts": parts if parts is not None else [{"kind": "text", "text": "文"}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "ui-mock", "data": base}


def contrast(fg, bg):
    def lum(hex_colour):
        value = hex_colour.lstrip("#")
        rgb = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    high, low = sorted((lum(fg), lum(bg)), reverse=True)
    return (high + 0.05) / (low + 0.05)


EVERY_PART = [
    {"kind": "text", "text": "本文"},
    {"kind": "bubble", "text": "左"},
    {"kind": "bubble", "text": "右", "side": "right"},
    {"kind": "input", "text": "入力", "icon": "🖼"},
    {"kind": "buttons", "items": [{"label": "やめる"}, {"label": "許可", "tone": "accent", "mark": "cursor"}]},
    {"kind": "menu", "items": ["app", "docs", "tests"], "selected": 2},
    {"kind": "checklist", "items": [{"text": "済んだ", "checked": True}, {"text": "まだ"}]},
    {"kind": "lines", "count": 2},
    {"kind": "image", "broken": True, "text": "崩れた画像"},
    {"kind": "chip", "text": "↺ 戻す"},
]


class UiMockTests(unittest.TestCase):
    def test_fixture_renders_window_mock(self):
        fragment = aa.figure_html(fixture_spec())
        label = "許可の前に中身を確かめる（投稿の模型を再構成）／確認／ファイルを書きかえます／ボタン：やめる、許可（ここを押す）／入力欄：見本.png を添付"
        self.assertEqual(fragment, '<figure class="aa-mock aa-mock-window" role="img" aria-label="' + label + '"><style>'
                         + aa._MOCK_CSS + '</style><div class="aa-mock-bar"><span class="aa-mock-dots" aria-hidden="true">'
                         '<i></i><i></i><i></i></span>確認</div><div class="aa-mock-body"><p>ファイルを書きかえます</p>'
                         '<div class="aa-mock-lines"><i></i><i></i><i></i></div><div class="aa-mock-buttons">'
                         '<span class="aa-mock-btn" style="--aa-c:#617083">やめる</span>'
                         '<span class="aa-mock-btn" style="--aa-c:var(--ui-accent,#9165c4)" data-mock-tone data-mock-cursor>'
                         '<b>▶</b>許可</span></div><div class="aa-mock-input">🖼<span>見本.png を添付</span><i></i></div>'
                         '</div></figure>')
        self.assertIsNone(MOTION.search(fragment))
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertNotIn("<figcaption", fragment)

    def test_every_part_kind(self):
        fragment = aa.figure_html(mock(EVERY_PART, chrome="plain"))
        self.assertTrue(fragment.startswith('<figure class="aa-mock aa-mock-plain" role="img" aria-label="模型／本文／左／右'
                                            '／入力欄：入力／ボタン：やめる、許可（ここを押す）／メニュー：app、docs（選択中）、tests'
                                            '／済：済んだ、未：まだ／画像（表示が壊れている）：崩れた画像／↺ 戻す"><style>'))
        self.assertNotIn("aa-mock-bar", fragment.split("</style>")[1])
        for piece in ('<p class="aa-mock-bubble">左</p>', '<p class="aa-mock-bubble" data-mock-right>右</p>',
                      '<div class="aa-mock-menu"><span class="aa-mock-menu-head">docs<b>▾</b></span><ul><li>app</li>'
                      '<li data-mock-selected>✓ docs</li><li>tests</li></ul></div>',
                      '<ul class="aa-mock-check"><li>☑<span>済んだ</span></li><li>☐<span>まだ</span></li></ul>',
                      '<div class="aa-mock-lines"><i></i><i></i></div>',
                      '<div class="aa-mock-image" data-mock-broken>✕</div><p>崩れた画像</p>',
                      '<span class="aa-mock-chip">↺ 戻す</span></div></figure>'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))

    def test_defaults_and_empty_cells(self):
        parts = [{"kind": "bubble", "text": "a", "side": ""}, {"kind": "input", "text": "", "icon": ""},
                 {"kind": "buttons", "items": [{"label": "OK", "tone": "", "mark": ""}]},
                 {"kind": "menu", "items": ["a", "b"], "selected": ""},
                 {"kind": "checklist", "items": [{"text": "a", "checked": ""}]},
                 {"kind": "image", "broken": "", "text": ""}, {"kind": "image"}]
        data = aa.validate_figure(mock(parts, chrome="", window_title=""))["data"]
        self.assertEqual(data, {"title": "模型", "chrome": "window", "parts": [
            {"kind": "bubble", "text": "a", "side": "left"}, {"kind": "input"},
            {"kind": "buttons", "items": [{"label": "OK", "tone": "neutral", "mark": ""}]},
            {"kind": "menu", "items": ["a", "b"]},
            {"kind": "checklist", "items": [{"text": "a", "checked": False}]},
            {"kind": "image", "broken": False}, {"kind": "image", "broken": False}]})
        fragment = aa.figure_html(mock(parts))
        self.assertIn('aria-label="模型／a／入力欄／ボタン：OK／メニュー：a、b／未：a／画像／画像"', fragment)
        self.assertIn('<i></i><i></i><i></i></span></div>', fragment)
        self.assertIn('<div class="aa-mock-input"><span></span><i></i></div>', fragment)
        self.assertIn('<span class="aa-mock-menu-head">a<b>▾</b></span><ul><li>a</li><li>b</li></ul>', fragment)
        self.assertEqual(fragment.count('<div class="aa-mock-image">🖼</div>'), 2)
        note = aa.figure_html(mock(chrome="note"))
        self.assertIn('class="aa-mock aa-mock-note"', note)
        self.assertNotIn('aa-mock-bar"', note)

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        body = aa.figure_markdown(spec).split("\n", 1)[1].rsplit("\n" + FENCE, 1)[0]
        self.assertEqual(aa.parse_figure_json(body), spec)
        self.assertEqual(aa.figure_fence_html(body), aa.figure_html(spec))
        self.assertEqual(aa.validate_figure(copy.deepcopy(spec)), spec)
        template = aa.figure_html(aa.figure_template("ui-mock"))
        self.assertTrue(template.endswith('<div class="aa-mock-body"><p>Text</p></div></figure>'))

    def test_limits(self):
        fragment = aa.figure_html(mock([{"kind": "text", "text": "x" * 120}] * 10))
        self.assertEqual(fragment.count("<p>"), 10)
        aa.validate_figure(mock([{"kind": "buttons", "items": [{"label": "b"}] * 3},
                                 {"kind": "menu", "items": ["m"] * 6, "selected": 6},
                                 {"kind": "checklist", "items": [{"text": "c"}] * 6}, {"kind": "lines", "count": 6}]))

    def test_note_colours_meet_contrast(self):
        self.assertGreaterEqual(contrast(aa._MOCK_NOTE_FG, aa._MOCK_NOTE_BG), 4.5)
        self.assertIn(f"background:{aa._MOCK_NOTE_BG};color:{aa._MOCK_NOTE_FG}", aa._MOCK_CSS)
        self.assertIn(f".aa-mock-note{{--ui-fg:{aa._MOCK_NOTE_FG};", aa._MOCK_CSS)

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        parts = [{"kind": "text", "text": bad}, {"kind": "bubble", "text": bad}, {"kind": "input", "text": bad},
                 {"kind": "buttons", "items": [{"label": bad}]}, {"kind": "menu", "items": [bad]},
                 {"kind": "checklist", "items": [{"text": bad}]}, {"kind": "image", "text": bad}, {"kind": "chip", "text": bad}]
        fragment = aa.figure_html(mock(parts, title=bad + '"', window_title=bad))
        self.assertNotIn("<img", fragment)
        self.assertEqual(fragment.count("&lt;img src=x onerror=alert(1)&gt;"), 20)
        self.assertIn("&quot;", fragment.split(">", 1)[0])

    def test_invalid_mocks_are_rejected(self):
        text = {"kind": "text", "text": "a"}
        cases = {
            "no parts": {"parts": []},
            "11 parts": {"parts": [text] * 11},
            "parts text": {"parts": "a"},
            "part text": {"parts": ["a"]},
            "unknown kind": {"parts": [{"kind": "video", "text": "a"}]},
            "missing kind": {"parts": [{"text": "a"}]},
            "bad chrome": {"chrome": "tablet"},
            "window title on note": {"chrome": "note", "window_title": "a"},
            "text 121": {"parts": [{"kind": "text", "text": "x" * 121}]},
            "empty text": {"parts": [{"kind": "text", "text": " "}]},
            "text extra": {"parts": [{"kind": "text", "text": "a", "side": "left"}]},
            "bad side": {"parts": [{"kind": "bubble", "text": "a", "side": "up"}]},
            "icon 3": {"parts": [{"kind": "input", "icon": "abc"}]},
            "4 buttons": {"parts": [{"kind": "buttons", "items": [{"label": "b"}] * 4}]},
            "no buttons": {"parts": [{"kind": "buttons", "items": []}]},
            "button tone": {"parts": [{"kind": "buttons", "items": [{"label": "b", "tone": "pink"}]}]},
            "button mark": {"parts": [{"kind": "buttons", "items": [{"label": "b", "mark": "blink"}]}]},
            "button extra": {"parts": [{"kind": "buttons", "items": [{"label": "b", "href": "https://a.example"}]}]},
            "7 menu": {"parts": [{"kind": "menu", "items": ["m"] * 7}]},
            "menu item": {"parts": [{"kind": "menu", "items": [1]}]},
            "selected 0": {"parts": [{"kind": "menu", "items": ["a"], "selected": 0}]},
            "selected 2": {"parts": [{"kind": "menu", "items": ["a"], "selected": 2}]},
            "selected text": {"parts": [{"kind": "menu", "items": ["a"], "selected": "a"}]},
            "selected bool": {"parts": [{"kind": "menu", "items": ["a"], "selected": True}]},
            "7 checks": {"parts": [{"kind": "checklist", "items": [{"text": "c"}] * 7}]},
            "checked text": {"parts": [{"kind": "checklist", "items": [{"text": "c", "checked": "yes"}]}]},
            "lines 0": {"parts": [{"kind": "lines", "count": 0}]},
            "lines 7": {"parts": [{"kind": "lines", "count": 7}]},
            "lines text": {"parts": [{"kind": "lines", "count": "3"}]},
            "broken text": {"parts": [{"kind": "image", "broken": "true"}]},
            "top field": {"blink": True},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(mock(**data))


class UiMockInsideTests(unittest.TestCase):
    """A9: a card-board card and a still frame can hold a ui-mock; its CSS is written once."""

    def board(self, **card):
        return {"schema": aa.FIGURE_SCHEMA, "kind": "card-board", "data": {"title": "盤", "cards": [
            {"id": "a", "title": "新しい仕事は新しいチャットで", "lines": [{"text": "一行"}], **card},
            {"id": "b", "title": "二枚目", "lines": [{"text": "一行"}], **card}]}}

    def test_board_card_holds_a_mock(self):
        parts = [{"kind": "chip", "text": "＋新しく"}]
        fragment = aa.figure_html(self.board(**{"ui-mock": {"parts": parts}}))
        self.assertEqual(fragment.count(aa._MOCK_CSS), 1)
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIn('<div class="aa-board-body"><figure class="aa-mock aa-mock-window" role="img" '
                      'aria-label="新しい仕事は新しいチャットで／＋新しく"><div class="aa-mock-bar">', fragment)
        plain = aa.figure_html(self.board())
        self.assertNotIn("aa-mock", plain)
        drawn = aa.figure_text(self.board(**{"ui-mock": {"parts": parts}}))
        self.assertIn("\n新しい仕事は新しいチャットで\n  一行\n  ╭────────────╮\n  │            │\n  ├────────────┤\n"
                      "  │ (＋新しく) │\n  ╰────────────╯\n", drawn)
        self.assertIn("新しい仕事は新しいチャットで", aa.figure_text(self.board()))
        for bad in ({"ui-mock": "a"}, {"ui-mock": {"parts": parts}, "diagram": {"layout": "strip"}},
                    {"ui-mock": {"parts": []}}):
            with self.subTest(card=bad):
                with self.assertRaises(ValueError):
                    aa.validate_figure(self.board(**bad))

    def test_frames_hold_mocks(self):
        frames = {"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {"title": "入力の途中", "frames": [
            {"label": "入力前", "ui-mock": {"parts": [{"kind": "input"}]}},
            {"label": "入力後", "ui-mock": {"parts": [{"kind": "input", "text": "直して"}]}}]}}
        self.assertIn("ui-mock", aa._FRAME_BODIES)
        fragment = aa.figure_html(frames)
        self.assertEqual(fragment.count(aa._MOCK_CSS), 1)
        self.assertIn('<figcaption>② 入力後</figcaption><figure class="aa-mock aa-mock-window" role="img" '
                      'aria-label="入力後／入力欄：直して">', fragment)
        self.assertIsNone(MOTION.search(fragment))
        self.assertNotIn(aa._MOCK_CSS, aa.figure_html(aa.figure_template("frames")))


if __name__ == "__main__":
    unittest.main()
