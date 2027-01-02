"""ui-mock figure: a small static screen mock (window, note or plain) built from drawn parts, never real controls."""
import copy, re, unittest
from pathlib import Path

import ascii_artist as aa

ROOT = Path(__file__).resolve().parents[1]
FENCE = "\x60" * 3
MOTION = re.compile(r"@keyframes|animation|transition|<script|image/gif", re.IGNORECASE)
CONTROLS = re.compile(r"<(button|input|select|textarea|img)\b|tabindex", re.IGNORECASE)


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "permission-check-ui-mock.toon").read_bytes(), input_format="toon")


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
                      '<div class="aa-mock-chips"><span class="aa-mock-chip">↺ 戻す</span></div></div></figure>'):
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


PATTERNS = [
    {"kind": "tabs", "items": ["すべて", "未読"], "selected": 2},
    {"kind": "radio", "items": ["個人", "チーム"], "selected": 1},
    {"kind": "breadcrumb", "items": ["ホーム", "12月"]},
    {"kind": "stepper", "items": ["入力", "確認", "完了"], "selected": 2},
    {"kind": "pagination", "count": 3, "selected": 2},
    {"kind": "toggle", "text": "通知", "on": True},
    {"kind": "slider", "value": 40, "text": "音量"},
    {"kind": "progress", "value": 60},
    {"kind": "rating", "value": 4},
    {"kind": "toast", "text": "保存しました", "tone": "success", "icon": "✓"},
]
MORE_PATTERNS = [
    {"kind": "field", "label": "メール", "text": "a@b", "note": "形式が違います", "invalid": True},
    {"kind": "rows", "items": [{"text": "見積もり", "icon": "田", "note": "10:24"}, {"text": "請求書"}]},
    {"kind": "table", "rows": [["記事", "閲覧"], ["枠と影", "310"]]},
    {"kind": "stats", "items": [{"label": "記事", "value": "12"}]},
    {"kind": "nav", "items": [{"label": "ホーム", "icon": "🏠"}, {"label": "設定"}]},
    {"kind": "accordion", "items": [{"text": "開いた", "open": True}, {"text": "閉じた"}]},
    {"kind": "divider", "text": "くわしく"},
    {"kind": "canvas", "lines": ["╭─╮", "╰─╯"], "text": "波形", "tone": "info"},
]
PANELS = [
    {"kind": "statusbar", "time": "21:08", "icons": ["📶", "🛜", "🔋"]},
    {"kind": "appbar", "leading": "☰", "avatar": "◯", "title": "Muse", "actions": ["📞", "🎁"]},
    {"kind": "text", "text": "検証対象", "look": "heading"},
    {"kind": "image", "art": "웃웃웃"},
    {"kind": "text", "text": "試作", "look": "muted"},
    {"kind": "tabs", "look": "segments", "items": ["発光", "カラー"], "selected": 2},
    {"kind": "select", "text": "姿勢", "items": ["歩行", "眼鏡"]},
    {"kind": "gallery", "thumb": "handheld", "items": [{"title": "320 px", "note": "検証待ち", "art": "웃", "tone": "accent"},
                                                       {"title": "1280 px"}]},
    {"kind": "card", "title": "新しい投稿", "text": "UIモックを作りました", "note": "3分前", "action": "開く", "tone": "info"},
    {"kind": "fab", "icon": "＋", "label": "投稿", "tone": "accent"},
]

SHAPES = [
    {"kind": "text", "text": "128", "look": "display"},
    {"kind": "cells", "header": True, "rows": [["", "A", "B"], [1, "空", "空"], [2, "済", "空"]], "chosen": ["r2c3"], "off": ["済"],
     "tones": [{"cell": "r2c2", "tone": "success"}]},
    {"kind": "pairs", "items": [{"label": "通常", "value": "900 円", "look": "strike"}, {"label": "合計", "value": "800 円", "look": "total"}]},
    {"kind": "timeline", "items": [{"time": "9:10", "text": "受付", "state": "done"}, {"time": "12:40", "text": "配達中", "note": "東", "state": "now"},
                                   {"text": "到着", "state": "todo"}]},
    {"kind": "bars", "items": [{"label": "設計", "value": 40, "tone": "info"}, {"label": "実装", "from": 50, "value": 50, "note": "5日"}]},
    {"kind": "barcode", "look": "qr", "text": "読めません"},
    {"kind": "columns", "items": [{"title": "左", "parts": [{"kind": "chip", "text": "急ぎ"}]},
                                  {"title": "右", "wide": True, "parts": [{"kind": "text", "text": "本文"}, {"kind": "divider"}]}]},
]


COUNTS = [{"kind": "chip", "text": "すべて", "on": True}, {"kind": "chip", "text": "LIVE", "tone": "danger"},
          {"kind": "chip", "text": "ふつう"}, {"kind": "quantity", "text": "靴下", "value": 2, "note": "¥980"},
          {"kind": "quantity", "text": "大人", "value": 0}]   # 🏷 a chosen and a toned chip, − 2 ＋
SHEETS = [{"kind": "bubble", "text": "2枚ください", "side": "right"},
          {"kind": "card", "title": "枚数", "close": True, "parts": [{"kind": "quantity", "text": "一般", "value": 2},
                                                                     {"kind": "chip", "text": "決定", "on": True}]},
          {"kind": "card", "parts": [{"kind": "text", "text": "枠だけ"}]}]   # 🗂 a card in the flow, with and without its bar

SCIENCE = [  # 📈 the workshop figures: chart, formula, code, flow and scaled boxes
    {"kind": "chart", "series": [{"label": "R=0.9", "points": [-0.5, 0.02, 0, 1, 0.5, 0.02]}]},
    {"kind": "formula", "text": "E = S^γ / (S^γ + L^γ)"},
    {"kind": "code", "lines": ["failed.push('empty_scrollport');"]},
    {"kind": "flow", "items": [{"text": "過去"}, {"text": "候補"}]},
    {"kind": "box", "items": [{"label": "正常", "width": 160, "height": 80}]},
]

class UiMockPatternTests(unittest.TestCase):
    """The parts that draw a common screen pattern, and the phone, browser and dialog chromes."""

    def test_every_part_kind_is_covered_by_a_test_list(self):
        self.assertEqual({part["kind"] for part in EVERY_PART + PATTERNS + MORE_PATTERNS + PANELS + SHAPES + COUNTS + SHEETS + SCIENCE},
                         set(aa._MOCK_PART_FIELDS))

    def test_patterns_draw_their_state_without_a_real_control(self):
        fragment = aa.figure_html(mock(PATTERNS, chrome="phone", window_title="受信箱"))
        self.assertTrue(fragment.startswith(
            '<figure class="aa-mock aa-mock-phone" role="img" aria-label="模型／受信箱／タブ：すべて、未読（選択中）'
            '／選択肢：個人（選択中）、チーム／現在地：ホーム › 12月／手順：入力（済）、確認（いま）、完了／ページ：2／3'
            '／通知：オン／音量：40／進み具合：60%／評価：4／5／お知らせ：保存しました"><style>'))
        for piece in ('<div class="aa-mock-bar"><i class="aa-mock-notch" aria-hidden="true"></i>受信箱</div>',
                      '<div class="aa-mock-tabs"><span>すべて</span><span data-mock-selected>未読</span></div>',
                      '<ul class="aa-mock-check"><li>◉<span>個人</span></li><li>○<span>チーム</span></li></ul>',
                      '<p class="aa-mock-crumbs">ホーム<i>›</i><b>12月</b></p>',
                      '<ol class="aa-mock-steps"><li><b>✓</b>入力</li><li data-mock-selected><b>2</b>確認</li>'
                      '<li><b>3</b>完了</li></ol>',
                      '<div class="aa-mock-pages"><span>‹</span><span>1</span><span data-mock-selected>2</span>'
                      '<span>3</span><span>›</span></div>',
                      '<div class="aa-mock-toggle"><span>通知</span><b data-mock-on>オン<i></i></b></div>',
                      '<div class="aa-mock-meter"><span>音量</span><div class="aa-mock-track" style="--v:40"><i></i>'
                      '<u></u></div><b>40</b></div>',
                      '<div class="aa-mock-meter"><div class="aa-mock-track" style="--v:60"><i></i></div><b>60%</b></div>',
                      '<p class="aa-mock-rating"><b>★★★★☆</b></p>',
                      '<div class="aa-mock-toast" style="--aa-c:' + aa._BOARD_SOLID["success"]
                      + '"><b>✓</b><span>保存しました</span></div>'):
            self.assertIn(piece, fragment)
        more = aa.figure_html(mock(MORE_PATTERNS, chrome="dialog", window_title="登録"))
        self.assertIn('aria-label="模型／登録／入力欄 メール：a@b（エラー：形式が違います）／一覧：見積もり（10:24）、請求書'
                      '／表：記事、閲覧；枠と影、310／数値：記事 12／ナビ：ホーム（選択中）、設定'
                      '／折りたたみ：開いた（開）、閉じた（閉）／くわしく／キャンバス：波形">', more)
        for piece in ('<div class="aa-mock-bar"><span>登録</span><b aria-hidden="true">✕</b></div>',
                      '<div class="aa-mock-field" data-mock-invalid><b>メール</b><span>a@b</span>'
                      '<small>⚠ 形式が違います</small></div>',
                      '<ul class="aa-mock-rows"><li><b>田</b><span>見積もり</span><small>10:24</small><i>›</i></li>'
                      '<li><b></b><span>請求書</span><i>›</i></li></ul>',
                      '<div class="aa-mock-table" style="--n:2"><b>記事</b><b>閲覧</b><span>枠と影</span><span>310</span></div>',
                      '<div class="aa-mock-stats"><span><b>12</b>記事</span></div>',
                      '<div class="aa-mock-nav"><span data-mock-selected><b>🏠</b>ホーム</span><span>設定</span></div>',
                      '<ul class="aa-mock-fold"><li data-mock-open><b>▾</b><span>開いた</span><div class="aa-mock-lines">'
                      '<i></i><i></i></div></li><li><b>▸</b><span>閉じた</span></li></ul>',
                      '<div class="aa-mock-rule"><i></i><span>くわしく</span><i></i></div>',
                      '<div class="aa-mock-canvas" style="--aa-c:' + aa._BOARD_SOLID["info"] + '"><pre>╭─╮\n╰─╯</pre><small>波形</small></div>'):
            self.assertIn(piece, more)
        browser = aa.figure_html(mock(chrome="browser", window_title="example.com"))
        self.assertIn('<span class="aa-mock-url">example.com</span></div>', browser)
        for drawn in (fragment, more, browser):
            self.assertIsNone(CONTROLS.search(drawn))
            self.assertIsNone(MOTION.search(drawn))

    def test_defaults_escaping_and_round_trip(self):
        parts = aa.validate_figure(mock([
            {"kind": "tabs", "items": ["a", "b"]}, {"kind": "radio", "items": ["a", "b"], "selected": ""},
            {"kind": "pagination", "count": 2}, {"kind": "toggle", "text": "t", "on": ""},
            {"kind": "toast", "text": "t", "tone": "", "icon": ""}, {"kind": "field", "label": "l", "text": ""}]))["data"]["parts"]
        self.assertEqual(parts, [
            {"kind": "tabs", "items": ["a", "b"], "selected": 1}, {"kind": "radio", "items": ["a", "b"]},
            {"kind": "pagination", "count": 2, "selected": 1}, {"kind": "toggle", "text": "t", "on": False},
            {"kind": "toast", "text": "t", "tone": "neutral"}, {"kind": "field", "label": "l", "invalid": False}])
        bad = "<script>x</script>"
        fragment = aa.figure_html(mock([
            {"kind": "tabs", "items": [bad, bad]}, {"kind": "field", "label": bad, "text": bad, "note": bad},
            {"kind": "rows", "items": [{"text": bad, "note": bad}]}, {"kind": "table", "rows": [[bad, bad], [bad, bad]]},
            {"kind": "stats", "items": [{"label": bad, "value": bad}]}, {"kind": "toast", "text": bad}],
            chrome="browser", window_title=bad))
        self.assertNotIn("<script", fragment)
        for parts in (PATTERNS, MORE_PATTERNS):
            spec = mock(parts, chrome="dialog")
            again = aa.parse_figure_json(aa.figure_json(spec)) if hasattr(aa, "figure_json") else aa.validate_figure(spec)
            self.assertEqual(aa.figure_html(again), aa.figure_html(spec))
            self.assertEqual(aa.validate_figure(aa.validate_figure(spec)), aa.validate_figure(spec))

    def boxed(self, spec, corners, tees):
        """The rows inside the box, after checking the corners, the title rule and that every line is one width."""
        lines = aa.figure_text(spec).splitlines()[1:]
        width = aa.display_width(lines[0])
        self.assertEqual((lines[0][0], lines[0][-1], lines[-1][0], lines[-1][-1]), tuple(corners))
        self.assertEqual((lines[2][0], lines[2][-1]), tuple(tees))
        self.assertEqual({aa._cell_width(line) for line in lines}, {width})
        return [line[2:-2].rstrip() for line in lines[1:-1]]

    def test_patterns_in_a_terminal(self):
        self.assertEqual(self.boxed(mock(PATTERNS, chrome="dialog", window_title="登録"), "╔╗╚╝", "╠╣"), [
            "登録", "═" * 30, " すべて  [未読]", "◉ 個人", "○ チーム", "ホーム › 12月",
            "(✓) 入力 ─ [2] 確認 ─ (3) 完了", "‹ 1 [2] 3 ›", "通知 [オン ●]", "音量 ├────●──────┤ 40",
            "[██████░░░░] 60%", "★★★★☆", "▌ ✓ 保存しました"])
        self.assertEqual(self.boxed(mock(MORE_PATTERNS, chrome="phone"), "╭╮╰╯", "├┤")[2:], [
            "メール", "[ a@b ]", "⚠ 形式が違います", "(田) 見積もり — 10:24 ›", "( ) 請求書 ›", "記事   │ 閲覧",
            "───────┼─────", "枠と影 │ 310", "12  記事", "[🏠 ホーム]  設定", "▾ 開いた", "  ──────────", "▸ 閉じた",
            "── くわしく ──", "╭─╮", "╰─╯", "波形"])
        coloured = aa.figure_text(mock(PATTERNS), color=True)
        self.assertIn("\x1b[32m▌\x1b[0m ✓ 保存しました", coloured)
        self.assertEqual(re.sub(r"\x1b\[[0-9;]*m", "", coloured), aa.figure_text(mock(PATTERNS)))

    def test_a_dark_phone_chat_screen(self):
        parts = [
            {"kind": "statusbar", "time": "21:08", "icons": ["📶", "🛜", "🔋"]},
            {"kind": "appbar", "leading": "☰", "avatar": "◯", "title": "Muse", "actions": ["📞", "🎁"]},
            {"kind": "bubble", "text": "要観察です", "reaction": "❤️"},
            {"kind": "bubble", "side": "right", "tone": "info", "text": "マージする"},
            {"kind": "divider", "text": "午後8:24"},
            {"kind": "input", "leading": "＋", "text": "メッセージ", "trailing": "🎙"},
            {"kind": "nav", "items": [{"icon": icon} for icon in ("💬", "📄", "💡", "☑", "◯")]}]
        spec = mock(parts, chrome="phone", theme="dark")
        fragment = aa.figure_html(spec)
        self.assertIn('class="aa-mock aa-mock-phone aa-mock-dark"', fragment)
        self.assertEqual(aa.figure_html(mock(parts, chrome="phone", theme="auto")), aa.figure_html(mock(parts, chrome="phone")))
        self.assertIn('aria-label="模型／ステータスバー：21:08 📶 🛜 🔋／アプリバー：☰ ◯ Muse 📞 🎁／要観察です（リアクション：❤️）'
                      '／マージする／午後8:24／入力欄：メッセージ／ナビ：💬（選択中）、📄、💡、☑、◯"', fragment)
        for piece in ('<p class="aa-mock-bubble" data-mock-reaction><span class="aa-mock-reaction">❤️</span>要観察です</p>',
                      '<p class="aa-mock-bubble" data-mock-right style="--aa-c:' + aa._BOARD_SOLID["info"]
                      + '" data-mock-tone>マージする</p>',
                      '<div class="aa-mock-input">＋<span>メッセージ</span>🎙</div>',
                      '<div class="aa-mock-nav"><span data-mock-selected><b>💬</b></span>'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        rows = self.boxed(spec, "╭╮╰╯", "├┤")[2:]
        self.assertEqual(rows, ["21:08 📶 🛜 🔋", "☰ ◯ Muse 📞 🎁", "「要観察です」 ❤️", "        「マージする」", "── 午後8:24 ──",
                                "[ ＋ メッセージ 🎙 ]", "[💬]  📄   💡   ☑   ◯"])
        self.assertIn("\x1b[36m「マージする」\x1b[0m", aa.figure_text(spec, color=True))
        for name, data in {
                "theme": {"theme": "sepia"}, "note theme auto": {"chrome": "note", "theme": "auto"}, "note theme": {"chrome": "note", "theme": "dark"},
                "statusbar time": {"parts": [{"kind": "statusbar"}]},
                "statusbar icons": {"parts": [{"kind": "statusbar", "time": "21:08", "icons": ["a"] * 5}]},
                "appbar title": {"parts": [{"kind": "appbar"}]},
                "appbar actions": {"parts": [{"kind": "appbar", "title": "t", "actions": ["a"] * 4}]},
                "appbar action": {"parts": [{"kind": "appbar", "title": "t", "actions": ["abc"]}]},
                "bubble tone": {"parts": [{"kind": "bubble", "text": "t", "tone": "pink"}]},
                "reaction": {"parts": [{"kind": "bubble", "text": "t", "reaction": "abc"}]},
                "input icons": {"parts": [{"kind": "input", "icon": "a", "leading": "b"}]},
                "nav empty": {"parts": [{"kind": "nav", "items": [{}, {"icon": "💬"}]}]},
                "card title": {"parts": [{"kind": "card", "text": "t"}]},
                "card tone": {"parts": [{"kind": "card", "title": "t", "tone": "pink"}]},
                "fab icon": {"parts": [{"kind": "fab", "label": "投稿"}]},
                "fab tone": {"parts": [{"kind": "fab", "icon": "＋", "tone": "pink"}]},
                "canvas empty": {"parts": [{"kind": "canvas", "lines": []}]},
                "canvas long": {"parts": [{"kind": "canvas", "lines": ["x" * 49]}]},
                "canvas tone": {"parts": [{"kind": "canvas", "lines": ["x"], "tone": "pink"}]}}.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(mock(**data))

    def test_a_preview_panel_and_a_card_gallery_in_a_handheld(self):
        fragment = aa.figure_html(mock(PANELS, chrome="handheld"))
        self.assertIn('aria-label="模型／ステータスバー：21:08 📶 🛜 🔋／アプリバー：☰ ◯ Muse 📞 🎁／検証対象／画像／試作／切り替え：発光、カラー（選択中）／姿勢：歩行、眼鏡'
                      '／カード：320 px（検証待ち）、1280 px／カード：新しい投稿、UIモックを作りました（3分前）、開く／ボタン：＋ 投稿">', fragment)
        for piece in ('<div class="aa-mock-pad" aria-hidden="true">✚</div><div class="aa-mock-body">',
                      '<div class="aa-mock-statusbar"><b>21:08</b><span>📶🛜🔋</span></div>',
                      '<div class="aa-mock-appbar"><span>☰</span><span class="aa-mock-avatar">◯</span><b>Muse</b>'
                      '<span class="aa-mock-actions">📞🎁</span></div>',
                      '<p class="aa-mock-heading">検証対象</p>',
                      '<div class="aa-mock-image"><span class="aa-mock-art">웃웃웃</span></div>',
                      '<p class="aa-mock-muted">試作</p>',
                      '<div class="aa-mock-segments"><span>発光</span><span data-mock-selected>カラー</span></div>',
                      '<div class="aa-mock-selects"><span>姿勢</span><b>歩行<i>▾</i></b><b>眼鏡<i>▾</i></b></div>',
                      '<ul class="aa-mock-gallery" style="--n:2"><li><span class="aa-mock-thumb" style="--aa-c:'
                      + aa._BOARD_SOLID["accent"] + '" data-mock-handheld>✚<em>웃</em><i></i></span><b>320 px</b>'
                      '<small>検証待ち</small></li><li><span class="aa-mock-thumb" style="--aa-c:' + aa._BOARD_SOLID["neutral"]
                      + '" data-mock-handheld>✚<em>🖼</em><i></i></span><b>1280 px</b></li></ul>',
                      '<div class="aa-mock-card" style="--aa-c:' + aa._BOARD_SOLID["info"] + '"><b>新しい投稿</b>'
                      '<p>UIモックを作りました</p><small>3分前</small><span>開く</span></div>',
                      '<span class="aa-mock-fab" style="--aa-c:' + aa._BOARD_SOLID["accent"] + '">＋投稿</span>',
                      '</div><div class="aa-mock-keys" aria-hidden="true"><i></i><i></i></div></figure>'):
            self.assertIn(piece, fragment)
        plain = aa.figure_html(mock([{"kind": "gallery", "columns": 3, "items": [{"title": "a"}]}]))
        self.assertIn('style="--n:3"><li><span class="aa-mock-thumb" style="--aa-c:#617083"><em>🖼</em></span><b>a</b></li>', plain)
        self.assertNotIn("aa-mock-keys", plain.split("</style>")[1])
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))
        self.assertEqual(self.boxed(mock(PANELS, chrome="note"), "┌┐└┘", "││"), [
            "21:08 📶 🛜 🔋", "☰ ◯ Muse 📞 🎁", "検証対象", "[웃웃웃]", "試作", "発光 | [カラー]", "姿勢 [歩行 ▾] [眼鏡 ▾]",
            "[웃] 320 px — 検証待ち", "[▨] 1280 px", "▌ 新しい投稿", "  UIモックを作りました", "  3分前 · 開く",
            "             [＋ 投稿]"])
        lines = aa.figure_text(mock(PANELS, chrome="handheld")).splitlines()
        self.assertEqual((lines[1][0], lines[1][1], lines[2][0], lines[-1][-1]), ("╭", "━", "┃", "╯"))
        self.assertIn("\x1b[2m試作\x1b[22m", aa.figure_text(mock(PANELS), color=True))
        for name, part in {
                "look": {"kind": "text", "text": "t", "look": "loud"}, "art 5": {"kind": "image", "art": "abcde"},
                "1 segment": {"kind": "tabs", "look": "segments", "items": ["a"]}, "tabs look": {"kind": "tabs", "look": "pills", "items": ["a", "b"]},
                "the old segments kind": {"kind": "segments", "items": ["a", "b"]},
                "segment selected": {"kind": "tabs", "look": "segments", "items": ["a", "b"], "selected": 3},
                "no select": {"kind": "select", "items": []}, "4 selects": {"kind": "select", "items": ["a"] * 4},
                "select selected": {"kind": "select", "items": ["a"], "selected": 1},
                "9 cards": {"kind": "gallery", "items": [{"title": "a"}] * 9},
                "card title": {"kind": "gallery", "items": [{"note": "a"}]},
                "card tone": {"kind": "gallery", "items": [{"title": "a", "tone": "pink"}]},
                "columns 5": {"kind": "gallery", "columns": 5, "items": [{"title": "a"}]},
                "thumb": {"kind": "gallery", "thumb": "tablet", "items": [{"title": "a"}]}}.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(mock([part]))
        with self.assertRaises(ValueError):
            aa.validate_figure(mock(chrome="handheld", window_title="t"))

    def test_an_image_draws_line_art_from_coordinates(self):
        """Polylines and circles in model units with y upward: the same numbers a simulation gives."""
        part = {"kind": "image", "text": "姿勢", "lines": [[0, 0, -0.24, 0.97, 0.25, 1.84], [0.25, 1.84, 0.32, 2.44]],
                "dots": [[0.35, 2.66, 0.22]]}
        fragment = aa.figure_html(mock([part]))
        self.assertIn('／画像（線画）：姿勢">', fragment)
        self.assertIn(
            '<div class="aa-mock-image"><svg viewBox="-0.413 -3.053 1.156 3.226" aria-hidden="true" fill="none" '
            'stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            '<polyline vector-effect="non-scaling-stroke" points="0,0 -0.24,-0.97 0.25,-1.84"/>'
            '<polyline vector-effect="non-scaling-stroke" points="0.25,-1.84 0.32,-2.44"/>'
            '<circle vector-effect="non-scaling-stroke" cx="0.35" cy="-2.66" r="0.22"/></svg></div><p>姿勢</p>', fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        faced = aa.figure_html(mock([{"kind": "image", "lines": part["lines"], "faces": part["dots"]}]))
        self.assertIn('<svg viewBox="-0.413 -3.053 1.156 3.226"', faced)   # a face takes a dot's room
        self.assertIn('<g class="aa-mock-face" transform="translate(0.35 -2.66) scale(0.22)">'
                      '<circle vector-effect="non-scaling-stroke" r="1"/></g></svg>', faced)
        painted = aa.figure_html(mock([{"kind": "image", "faces": part["dots"],
                                        "face_colors": {"head": "#93c5fd", "eyes": "#FFFFFF"}}]))
        self.assertIn('<g class="aa-mock-face" transform="translate(0.35 -2.66) scale(0.22)" '
                      'style="--face-head:#93c5fd;--face-eyes:#FFFFFF"><circle', painted)
        dressed = {"kind": "image", "faces": part["dots"], "face_wear": ["glasses", "hat"], "face_colors": {"hat": "#065f46"}}
        self.assertIn('scale(0.22)" data-wear="glasses hat" style="--face-hat:#065f46"><circle', aa.figure_html(mock([dressed])))
        for wear, emoji in ((["glasses", "hat"], "🤓"), (["hat", "sunglasses"], "😎"), (["hat"], "🤠"), (["crown"], "🤴"), (["ribbon"], "😃"),
                            (["hat-left"], "🤠"), (["glasses", "crown-eyes"], "🤓"),
                            (["brows", "mustache", "hat"], "🥸"), (["beard"], "🧔"), (["brows"], "😃")):   # a host's placement suffix keeps the item
            shown = "".join(self.boxed(mock([{**dressed, "face_wear": wear, "face_colors": ""}], chrome="note"), "┌┐└┘", "││"))
            self.assertEqual((shown.count(emoji), sum(shown.count(other) for other in "😃🤓😎🤠🤴🥸🧔")), (1, 1))
        heads = self.boxed(mock([{"kind": "image", "lines": part["lines"], "faces": part["dots"]}], chrome="note"), "┌┐└┘", "││")
        self.assertEqual(len(heads), 8)
        self.assertEqual("".join(heads).count("😃"), 1)
        self.assertIn("😃", heads[0])                                   # the head is at the top, where the dot's circle was
        self.assertNotIn("😃", "".join(rows) if (rows := self.boxed(mock([part], chrome="note"), "┌┐└┘", "││")) else "")
        rows = self.boxed(mock([part], chrome="note"), "┌┐└┘", "││")
        self.assertEqual(len(rows), 9)
        self.assertEqual(rows[-1], "姿勢")
        self.assertTrue(all(set(row) <= {chr(code) for code in range(0x2800, 0x2900)} for row in rows[:-1]))
        self.assertGreater(sum(bin(ord(cell) - 0x2800).count("1") for row in rows[:-1] for cell in row), 40)
        flat = self.boxed(mock([{"kind": "image", "lines": [[0, 0, 3, 0]]}], chrome="note"), "┌┐└┘", "││")
        self.assertEqual(len(flat), 8)                                  # a level line still draws: no division by zero
        self.assertEqual(aa.validate_figure(aa.validate_figure(mock([part]))), aa.validate_figure(mock([part])))
        for name, bad in {
                "odd": {"lines": [[0, 0, 1]]}, "one point": {"lines": [[0, 0]]}, "17 points": {"lines": [[0, 0] * 17]},
                "17 lines": {"lines": [[0, 0, 1, 1]] * 17}, "text number": {"lines": [[0, 0, "1", 1]]},
                "nan": {"lines": [[0, 0, float("nan"), 1]]}, "huge": {"lines": [[0, 0, 1e7, 1]]}, "flat list": {"lines": [0, 0, 1, 1]},
                "dot size": {"dots": [[0, 0]]}, "dot radius": {"dots": [[0, 0, 0]]}, "9 dots": {"dots": [[0, 0, 1]] * 9},
                "with art": {"art": "웃", "lines": [[0, 0, 1, 1]]}, "face size": {"faces": [[0, 0]]}, "face radius": {"faces": [[0, 0, -1]]},
                "9 faces": {"faces": [[0, 0, 1]] * 9}, "face with art": {"art": "웃", "faces": [[0, 0, 1]]},
                "colors no face": {"dots": [[0, 0, 1]], "face_colors": {"head": "#ffffff"}},
                "wear no face": {"dots": [[0, 0, 1]], "face_wear": ["hat"]}, "wear twice": {"faces": [[0, 0, 1]], "face_wear": ["hat", "hat"]},
                "wear name": {"faces": [[0, 0, 1]], "face_wear": ['hat" onload="x']}, "wear text": {"faces": [[0, 0, 1]], "face_wear": "hat"},
                "5 worn": {"faces": [[0, 0, 1]], "face_wear": ["a", "b", "c", "d", "e"]},
                "color name": {"faces": [[0, 0, 1]], "face_colors": {"Head;x": "#ffffff"}},
                "color value": {"faces": [[0, 0, 1]], "face_colors": {"head": "red;stroke:url(x)"}},
                "color short": {"faces": [[0, 0, 1]], "face_colors": {"head": "#fff"}},
                "9 colors": {"faces": [[0, 0, 1]], "face_colors": {"a" * n: "#ffffff" for n in range(1, 10)}}, "broken": {"broken": True, "dots": [[0, 0, 1]]}}.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(mock([{"kind": "image", **bad}]))

    def test_a_chip_says_it_is_chosen_and_a_quantity_shows_its_count(self):
        """🏷 A chosen chip has ✓ and a thick underlined pill, never colour alone; − 2 ＋ is a picture of a count."""
        parts = COUNTS
        fragment = aa.figure_html(mock(parts))
        self.assertIn('aria-label="模型／すべて（選択中）／LIVE／ふつう／靴下：数量 2（¥980）／大人：数量 0"', fragment)
        for piece in ('<div class="aa-mock-chips"><span class="aa-mock-chip" data-mock-selected>✓ すべて</span>'
                      f'<span class="aa-mock-chip" style="--aa-c:{aa._BOARD_SOLID["danger"]}">LIVE</span>'
                      '<span class="aa-mock-chip">ふつう</span></div>',
                      '<div class="aa-mock-quantity"><span>靴下<small>¥980</small></span><b><i>−</i><em>2</em><i>＋</i></b></div>',
                      '<div class="aa-mock-quantity"><span>大人</span><b><i>−</i><em>0</em><i>＋</i></b></div>'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        drawn = aa.figure_text(mock(parts))
        for piece in ("(✓ すべて) (LIVE) (ふつう)", "靴下 ¥980 [− 2 ＋]", "大人 [− 0 ＋]"):
            self.assertIn(piece, drawn)
        self.assertEqual(aa.validate_figure(mock(parts))["data"]["parts"][2], {"kind": "chip", "text": "ふつう", "on": False})
        for bad in ({"kind": "chip", "text": "a", "on": "yes"}, {"kind": "chip", "text": "a", "tone": "pink"},
                    {"kind": "chip", "text": "a", "selected": 1}, {"kind": "quantity", "text": "a"},
                    {"kind": "quantity", "value": 1}, {"kind": "quantity", "text": "a", "value": 1000},
                    {"kind": "quantity", "text": "a", "value": -1}, {"kind": "quantity", "text": "a", "value": "2"},
                    {"kind": "quantity", "text": "a", "value": True}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                aa.validate_figure(mock([bad]))

    def test_a_card_with_parts_is_a_card_in_the_flow_and_shows_that_it_can_be_put_away(self):
        """🗂 The card's edge says where it ends; ✕ is drawn, not a control (the working one is a blocks screen with close)."""
        fragment = aa.figure_html(mock(SHEETS, chrome="phone"))
        self.assertIn('aria-label="模型／2枚ください／カード：枚数（閉じられる）／一般：数量 2／決定（選択中）／カード／枠だけ"', fragment)
        for piece in ('<div class="aa-mock-sheet"><div class="aa-mock-sheet-bar"><b>枚数</b><span>✕</span></div><div class="aa-mock-quantity">',
                      '<div class="aa-mock-sheet"><p>枠だけ</p></div>'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        rows = aa.figure_text(mock(SHEETS, chrome="phone")).splitlines()
        self.assertEqual({aa._cell_width(row) for row in rows[1:]}, {aa._cell_width(rows[1])})
        drawn = "\n".join(row.strip("│ ") for row in rows)
        self.assertIn("▛ 枚数 ✕\n▏ 一般 [− 2 ＋]\n▏ (✓ 決定)\n▛\n▏ 枠だけ", drawn)
        text = {"kind": "text", "text": "t"}
        for bad in ({"kind": "card"}, {"kind": "card", "parts": []}, {"kind": "card", "parts": [text] * 7},
                    {"kind": "card", "parts": [text], "close": "yes"}, {"kind": "card", "parts": [{"kind": "card", "parts": [text]}]},
                    {"kind": "card", "parts": [text], "text": "t"}, {"kind": "card", "parts": [text], "tone": "info"},
                    {"kind": "card", "title": "t", "close": True},
                    {"kind": "card", "parts": [{"kind": "columns", "items": [{"parts": [SHEETS[2]]}, {"parts": [text]}]}]}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                aa.validate_figure(mock([bad]))
        inside = {"kind": "columns", "items": [{"parts": [SHEETS[2]]}, {"parts": [text]}]}       # a column may hold a card
        self.assertIn('<div class="aa-mock-sheet">', aa.figure_html(mock([inside])))
        lanes = {"kind": "card", "title": "前と後", "parts": [{"kind": "columns", "items": [{"title": "いま", "parts": [text]},
                                                                                        {"title": "新しい", "parts": [text]}]}]}
        self.assertIn('<div class="aa-mock-sheet-bar"><b>前と後</b></div><div class="aa-mock-columns">', aa.figure_html(mock([lanes])))
        self.assertIn("▛ 前と後\n▏ いま │ 新しい\n▏ t    │ t", "\n".join(row.strip("│ ") for row in aa.figure_text(mock([lanes])).splitlines()))

    def test_close_gives_the_mock_one_working_control_that_takes_it_off_the_page(self):
        """✕ By choice only: a checkbox beside the picture, hidden with it by CSS :has(); the picture keeps its one label."""
        parts = [{"kind": "text", "text": "本文"}]
        plain = aa.validate_figure(mock(parts))
        self.assertNotIn("close", plain["data"])                                   # left out: the mock is a picture, as before
        self.assertEqual(aa.validate_figure(mock(parts, close=False)), plain)
        for chrome in aa._MOCK_CHROMES:
            with self.subTest(chrome=chrome):
                fragment = aa.figure_html(mock(parts, chrome=chrome, close=True))
                self.assertIn(f'<figure class="aa-mock aa-mock-{chrome}" role="group" aria-label="模型">', fragment)
                self.assertIn('<label class="aa-mock-close"><input type="checkbox" autocomplete="off" aria-label="模型 を閉じる">'
                              '<span aria-hidden="true">✕</span></label><div class="aa-mock-shot" role="img" aria-label="模型／', fragment)
                self.assertTrue(fragment.endswith("</div></figure>"))
                self.assertEqual(len(re.findall(r"<(button|input|select|textarea)\b", fragment)), 1)   # that one, and no other
                self.assertEqual(fragment.count("✕"), 1)                              # a dialog's drawn ✕ gives way to the real one
                self.assertIsNone(MOTION.search(fragment))
                self.assertIn(".aa-mock:has(>.aa-mock-close>input:checked){display:none}", fragment)
                rows = aa.figure_text(mock(parts, chrome=chrome, close=True)).splitlines()
                self.assertEqual(rows[0], "模型 ✕")
        for bad in ("yes", 1, None):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                aa.validate_figure(mock(parts, close=bad))

    def test_invalid_patterns_are_rejected(self):
        cases = {
            "1 tab": {"kind": "tabs", "items": ["a"]}, "6 tabs": {"kind": "tabs", "items": ["a"] * 6},
            "tab selected": {"kind": "tabs", "items": ["a", "b"], "selected": 3},
            "radio selected": {"kind": "radio", "items": ["a", "b"], "selected": 0},
            "crumb selected": {"kind": "breadcrumb", "items": ["a", "b"], "selected": 1},
            "step text": {"kind": "stepper", "items": ["a", 2]},
            "1 page": {"kind": "pagination", "count": 1}, "10 pages": {"kind": "pagination", "count": 10},
            "page selected": {"kind": "pagination", "count": 3, "selected": 4},
            "toggle on": {"kind": "toggle", "text": "t", "on": "yes"}, "toggle text": {"kind": "toggle"},
            "slider 101": {"kind": "slider", "value": 101}, "slider float": {"kind": "slider", "value": 1.5},
            "progress -1": {"kind": "progress", "value": -1}, "progress bool": {"kind": "progress", "value": True},
            "rating 6": {"kind": "rating", "value": 6},
            "toast tone": {"kind": "toast", "text": "t", "tone": "pink"},
            "toast icon": {"kind": "toast", "text": "t", "icon": "abc"},
            "field label": {"kind": "field", "text": "t"},
            "field invalid": {"kind": "field", "label": "l", "invalid": 1},
            "9 rows": {"kind": "rows", "items": [{"text": "a"}] * 9},
            "row extra": {"kind": "rows", "items": [{"text": "a", "href": "https://a.example"}]},
            "row icon": {"kind": "rows", "items": [{"text": "a", "icon": "abc"}]},
            "table 1 row": {"kind": "table", "rows": [["a", "b"]]},
            "table ragged": {"kind": "table", "rows": [["a", "b"], ["c"]]},
            "table 6 cells": {"kind": "table", "rows": [["a"] * 6, ["a"] * 6]}, "table 9 rows": {"kind": "table", "rows": [["a", "b"]] * 9},
            "table cell": {"kind": "table", "rows": [["a", 1], ["c", "d"]]},
            "5 stats": {"kind": "stats", "items": [{"label": "l", "value": "1"}] * 5},
            "stat value": {"kind": "stats", "items": [{"label": "l"}]},
            "1 nav": {"kind": "nav", "items": [{"label": "a"}]},
            "nav selected": {"kind": "nav", "items": [{"label": "a"}, {"label": "b"}], "selected": 3},
            "fold open": {"kind": "accordion", "items": [{"text": "a", "open": "yes"}]},
            "divider extra": {"kind": "divider", "count": 2},
            "cells ragged": {"kind": "cells", "rows": [["a", "b"], ["c"]]}, "cells 13": {"kind": "cells", "rows": [["a"] * 13]},
            "cell 13 letters": {"kind": "cells", "rows": [["a" * 13]]}, "cells look": {"kind": "cells", "rows": [["a"]], "look": "round"},
            "cells chosen": {"kind": "cells", "rows": [["a"]], "chosen": ["b"]}, "cells place": {"kind": "cells", "rows": [["a", ""]], "off": ["r1c2"]},
            "cells both": {"kind": "cells", "rows": [["a", "b"]], "chosen": ["a"], "off": ["r1c1"]},
            "cells tone": {"kind": "cells", "rows": [["a"]], "tones": [{"cell": "a", "tone": "pink"}]},
            "pairs look": {"kind": "pairs", "items": [{"label": "a", "value": "b", "look": "big"}]}, "pairs value": {"kind": "pairs", "items": [{"label": "a"}]},
            "timeline state": {"kind": "timeline", "items": [{"text": "a", "state": "late"}]},
            "bars over 100": {"kind": "bars", "items": [{"label": "a", "from": 60, "value": 41}]}, "bars text": {"kind": "bars", "items": [{"label": "a", "value": "3"}]},
            "barcode look": {"kind": "barcode", "look": "aztec"}, "1 column": {"kind": "columns", "items": [{"parts": [{"kind": "divider"}]}]},
            "columns in columns": {"kind": "columns", "items": [{"parts": [{"kind": "columns", "items": []}]}] * 2},
            "labels alone": {"kind": "image", "labels": [{"x": 0, "y": 0, "text": "a"}]},
            "label 13 letters": {"kind": "image", "dots": [[0, 0, 1]], "labels": [{"x": 0, "y": 0, "text": "a" * 13}]},
        }
        for name, part in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(mock([part]))
        for chrome in ("note", "plain", "watch", "tv", "paper"):
            with self.assertRaises(ValueError):
                aa.validate_figure(mock(chrome=chrome, window_title="t"))
        with self.assertRaises(ValueError):
            aa.validate_figure(mock(chrome="paper", theme="dark"))
        with self.assertRaises(ValueError):
            aa.validate_figure(mock(chrome="tablet"))

    def test_shapes_draw_the_same_words_in_html_and_in_a_terminal(self):
        fragment = aa.figure_html(mock(SHAPES, chrome="panel", window_title="受付機"))
        self.assertIn('aria-label="模型／受付機／128／ます目：A、B；1、空、空（選択中）；2、済（不可）、空／明細：通常 900 円（取り消し線）、合計 800 円'
                      '／経過：9:10 受付（済）、12:40 配達中（いま）（東）、到着（これから）／棒：設計 40%、実装 5日／QRコードの見本：読めません'
                      '／列：左／急ぎ／列：右／本文"', fragment)
        for piece in ('<div class="aa-mock-bar">受付機</div>', '<p class="aa-mock-display">128</p>',
                      '<div class="aa-mock-cells" style="--n:3"><i></i><b>A</b><b>B</b><span>1</span>'
                      f'<span data-mock-tone style="--aa-c:{aa._BOARD_SOLID["success"]}">空</span><span data-mock-chosen>空</span>'
                      '<span>2</span><span data-mock-off>済</span><span>空</span></div>',
                      '<li data-mock-look="total"><span>合計</span><i></i><b>800 円</b></li>',
                      '<li data-mock-now><b>◉</b><span>配達中</span><em>12:40</em><small>東</small></li>',
                      ';--f:50;--v:50"></i><small>5日</small>', '<i><b>見本</b></i><span>読めません</span>',
                      '<div data-mock-wide><h6>右</h6><p>本文</p><div class="aa-mock-rule"><i></i></div></div>'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))
        rows = aa.figure_text(mock(SHAPES, chrome="panel", window_title="受付機")).splitlines()
        self.assertEqual({aa._cell_width(row) for row in rows[1:]}, {aa._cell_width(rows[1])})
        drawn = "\n".join(row.strip("┃ ") for row in rows)
        for piece in ("1   空 [空]", "2  ×済  空", "通常 ·· ~900 円~\n────────────────\n合計 ···· 800 円", "◉ 12:40 配達中\n│       東",
                      "実装 ▕░░░░░░░░░░██████████▏ 5日", "左     │ 右", "(急ぎ) │ 本文"):
            self.assertIn(piece, drawn)
        spec = mock(SHAPES)
        self.assertEqual(aa.validate_figure(aa.validate_figure(spec)), aa.validate_figure(spec))
        self.assertGreaterEqual(contrast("#22211d", "#fffdf6"), 4.5)   # paper: its own ink in both themes

    def test_line_art_carries_its_labels(self):
        spec = mock([{"kind": "image", "text": "道", "lines": [[0, 0, 10, 0]], "labels": [{"x": 1, "y": 1, "text": "<駅>"}, {"x": 9, "y": 0, "text": 2}]}])
        fragment = aa.figure_html(spec)
        self.assertIn('画像（線画）：道（&lt;駅&gt;、2）', fragment)
        self.assertRegex(fragment, r'<text x="1" y="-1" font-size="[\d.]+">&lt;駅&gt;</text>')
        self.assertIn("<駅>", aa.figure_text(spec))
        edge = mock([{"kind": "image", "text": "道", "lines": [[0, 0, 10, 0]], "labels": [{"x": 10, "y": 0, "text": "とても長い名前の駅"}]}])
        x, _, width, _ = map(float, re.search(r'viewBox="([^"]+)"', aa.figure_html(edge))[1].split())
        self.assertGreater(x + width, 11.5)   # the drawing widens for a name at its edge

    def test_chart_formula_code_flow_box_and_table_foot(self):
        parts = [
            {"kind": "chart", "text": "透過率", "x_label": "FSR比", "y_label": "透過率",
             "threshold": {"value": 0.5, "label": "半値"}, "cursor": {"value": -0.2, "label": "-0.2"},
             "band": {"from": 0.8, "to": 1, "label": "fail", "tone": "danger"},
             "series": [{"label": "R=0.1", "note": "0.46", "points": [-0.5, 0.35, 0, 0.85, 0.5, 0.35]},
                        {"label": "R=0.9", "note": "0.05", "points": [-0.5, 0.02, 0, 1, 0.5, 0.02]}],
             "marks": [{"x": 0, "y": 1, "text": "頂点"}]},
            {"kind": "chart", "look": "scatter", "diagonal": True,
             "series": [{"label": "実測", "points": [10, 18, 40, 55, 85, 78]}]},
            {"kind": "formula", "text": "E = S^γ / (S^γ + L^γ)",
             "items": [{"label": "S", "value": "強さ"}], "note": "残差は対角線からのずれ"},
            {"kind": "code", "text": "JavaScript", "tone": "danger",
             "lines": ["if (width <= 0 || height <= 0)", "  failed.push('empty_scrollport');"]},
            {"kind": "flow", "items": [{"text": "過去"}, {"text": "採用中", "mark": "✓", "tone": "success"},
                                       {"text": "候補", "note": "新しいpin"}]},
            {"kind": "box", "items": [{"label": "正常", "width": 160, "height": 80},
                                      {"label": "変異", "width": 160, "height": 0, "note": "外側だけ", "tone": "danger"}]},
            {"kind": "table", "rows": [["対象", "English"], ["P9", "×→✓"]], "foot": ["合計", "6/12→12/12"],
             "tones": [{"cell": "×→✓", "tone": "success"}]},
        ]
        spec = mock(parts, chrome="plain")
        fragment = aa.figure_html(spec)
        for piece in ('class="aa-mock-chart"', "<polyline", 'stroke-dasharray="5 3"', "半値", "R=0.9 0.05",
                      'class="aa-mock-formula"', "E = S^γ", 'class="aa-mock-source"',
                      "empty_scrollport", 'class="aa-mock-flow"', "✓採用中",
                      'class="aa-mock-boxes"', "160×0", "data-mock-empty",
                      'data-mock-foot>合計<', 'data-mock-tone'):
            self.assertIn(piece, fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))
        text = aa.figure_text(spec)
        for piece in ("FSR比", "─ R=0.1 0.46", "しきい値 半値 0.5", "カーソル -0.2 -0.2", "帯 fail 0.8..1",
                      "E = S^γ", "│ if (width", "[過去]", "↓", "変異 160×0", "（高さ0）", "合計", "6/12→12/12"):
            self.assertIn(piece, text)
        self.assertEqual(aa.validate_figure(aa.validate_figure(spec)), aa.validate_figure(spec))
        for bad in ({"kind": "chart", "series": [{"label": "x", "points": [0, 1]}]},
                    {"kind": "chart", "series": [{"label": "x", "points": [0, 1, 2]}]},
                    {"kind": "chart", "band": {"from": 2, "to": 1},
                     "series": [{"label": "x", "points": [0, 0, 1, 1]}]},
                    {"kind": "code", "lines": ["x" * 73]},
                    {"kind": "flow", "items": [{"text": "一つだけ"}]},
                    {"kind": "box", "items": [{"label": "空", "width": 0, "height": 0}]},
                    {"kind": "table", "rows": [["a", "b"], ["c", "d"]], "foot": ["合計"]},
                    {"kind": "table", "rows": [["a", "b"], ["c", "d"]],
                     "tones": [{"cell": "無い", "tone": "danger"}]}):
            with self.assertRaises(ValueError):
                aa.figure_html(mock([bad]))

    def test_contour_frame_and_corner_badge(self):
        spec = mock([
            {"kind": "image", "faces": [[0, 0, 10]], "frame": "oval",
             "frame_tone": "accent", "frame_offset": 2},
            {"kind": "appbar", "title": "相手", "avatar": "🙂", "frame": "circle", "badge": "dot"},
            {"kind": "bubble", "text": "こんにちは", "badge": "dot"},
            {"kind": "input", "text": "メッセージ", "frame": "pill"},
            {"kind": "chip", "text": "ホーム", "on": True, "badge": "3", "badge_at": "top-right"},
        ], chrome="phone", window_title="チャット", theme="dark")
        fragment = aa.figure_html(spec)
        # The oval contour, the avatar's circle and the pill input are drawn;
        # the unread dots and the count badge overlap their corners.
        self.assertEqual(fragment.count('data-mock-frame="oval"'), 1)
        self.assertEqual(fragment.count('data-mock-frame="circle"'), 1)
        self.assertEqual(fragment.count('data-mock-frame="pill"'), 1)
        self.assertEqual(fragment.count('data-mock-badge="dot"'), 2)
        self.assertIn("outline-offset:0.7rem", fragment)   # the second ring, held off by frame_offset 2
        self.assertIn("バッジ：未読", fragment)
        self.assertIn("バッジ：3", fragment)
        self.assertIsNone(CONTROLS.search(fragment))
        self.assertIsNone(MOTION.search(fragment))
        text = aa.figure_text(spec)
        self.assertIn("(🙂) • 相手", text)                  # contour and dot on the avatar itself
        self.assertIn("「こんにちは」 •", text)
        self.assertIn("<[ メッセージ ]>", text)
        self.assertIn("(✓ ホーム) 3", text)
        self.assertIn("((", text)                           # the doubled oval contour
        widths = {aa._cell_width(row) for row in text.splitlines()[1:]}
        self.assertEqual(len(widths), 1)
        # A part without frame or badge is drawn exactly as before.
        plain = aa.figure_html(mock([{"kind": "bubble", "text": "左"}]))
        self.assertNotIn("data-mock-frame", plain)
        self.assertNotIn("data-mock-badge", plain)

    def test_contour_frame_and_badge_validation(self):
        for bad in ({"kind": "text", "text": "x", "frame": "star"},
                    {"kind": "text", "text": "x", "frame_tone": "accent"},
                    {"kind": "text", "text": "x", "frame_offset": 1},
                    {"kind": "text", "text": "x", "frame": "oval", "frame_offset": 3},
                    {"kind": "text", "text": "x", "frame": "oval", "frame_tone": "pink"},
                    {"kind": "text", "text": "x", "badge": "abc"},
                    {"kind": "text", "text": "x", "badge_at": "top-left"},
                    {"kind": "text", "text": "x", "badge": "dot", "badge_at": "middle"}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                aa.figure_html(mock([bad]))

    def test_the_catalog_provider_reads_the_one_authored_manuscript(self):
        import tempfile, tomllib
        from unittest.mock import patch

        authored = (ROOT / "docs" / "ui-mock-screens.md").read_bytes()
        self.assertEqual(aa.ui_mock_catalog_bytes(), authored)
        source = authored.decode("utf-8")
        self.assertEqual(len(re.findall(r"^~~~toon\n(ui-mock:\n.*?)^~~~$", source, re.M | re.S)), 409)
        self.assertEqual(len(re.findall(r"^~~~toon\nblocks(\[.*?)^~~~$", source, re.M | re.S)), 184)
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["setuptools"]
        self.assertEqual(config["package-dir"]["_ascii_artist_manuscripts"], "docs")
        self.assertEqual(config["package-data"]["_ascii_artist_manuscripts"], ["ui-mock-screens.md"])
        with tempfile.TemporaryDirectory() as directory:
            checkout = Path(directory)
            (checkout / "pyproject.toml").write_text('[project]\nname = "ascii-artist-dev"\n', encoding="utf-8")
            with patch.object(aa, "__file__", str(checkout / "ascii_artist.py")):
                # An incomplete owner checkout must not silently read an installed stale copy.
                with self.assertRaises(FileNotFoundError):
                    aa.ui_mock_catalog_bytes()
            (checkout / "pyproject.toml").write_text('[project]\nname = "other-consumer"\n', encoding="utf-8")
            (checkout / "docs").mkdir()
            (checkout / "docs" / "ui-mock-screens.md").write_bytes(b"not the owner")
            with patch.object(aa, "__file__", str(checkout / "ascii_artist.py")):
                # Neither unrelated docs nor an ambient namespace is an owned package resource.
                with self.assertRaises(FileNotFoundError):
                    aa.ui_mock_catalog_bytes()
                package = checkout / "_ascii_artist_manuscripts"
                package.mkdir()
                (package / "ui-mock-screens.md").write_bytes(authored)
                self.assertEqual(aa.ui_mock_catalog_bytes(), authored)

    def test_every_documented_mock_is_drawn_straight_and_named_once(self):
        for name in ("ui-mocks.md", "ui-mock-screens.md"):
            titles = []
            source = (ROOT / "docs" / name).read_text(encoding="utf-8")
            for fence in re.findall(r"^~~~toon\n(ui-mock:\n.*?)^~~~$", source, re.M | re.S):
                spec = aa.parse_figure(fence.encode(), input_format="toon")
                title = spec["data"]["title"]
                with self.subTest(screen=title):
                    self.assertIsNone(CONTROLS.search(aa.figure_html(spec)))
                    widths = {aa._cell_width(row) for row in aa.figure_text(spec).splitlines()[1:]}
                    self.assertEqual(len(widths), 1)
                    self.assertLessEqual(max(widths), 100)
                titles.append(title)
            self.assertEqual(sorted(titles), sorted(set(titles)))

    def test_account_and_support_mock_designs_preserve_static_patterns(self):
        source = (ROOT / "docs" / "ui-mock-screens.md").read_text(encoding="utf-8")
        screens = {}
        names = {"定期契約の詳細と次回請求", "クリエイターの支援会員カード", "応援メッセージの記入とプレビュー"}
        for fence in re.findall(r"^~~~toon\n(ui-mock:\n.*?)^~~~$", source, re.M | re.S):
            spec = aa.parse_figure(fence.encode(), input_format="toon")
            data = spec["data"]
            if data["title"] in names:
                screens[data["title"]] = data["parts"]
                self.assertIsNone(CONTROLS.search(aa.figure_html(spec)))
        self.assertEqual(set(screens), names)
        account, support, letter = (
            screens[title] for title in ("定期契約の詳細と次回請求", "クリエイターの支援会員カード", "応援メッセージの記入とプレビュー")
        )
        self.assertEqual(next(part for part in account if part["kind"] == "pairs")["items"][0]["value"],
                         "テストカード（見本）")
        self.assertEqual(next(part for part in support if part["kind"] == "gallery")["items"][0]["art"], "✦")
        field = next(part for part in letter if part["kind"] == "field")
        self.assertEqual(field["label"], f"{len(field['text'])}/50 文字")
        self.assertTrue(next(part for part in letter if part["kind"] == "checklist")["items"][0]["checked"])
        self.assertEqual(next(part for part in letter if part["kind"] == "buttons")["items"][0]["label"], "プレビュー")

    def test_location_settings_and_puzzle_screen_mock_designs(self):
        source = (ROOT / "docs" / "ui-mock-screens.md").read_text(encoding="utf-8")
        names = ("端末を探す地図と浮かぶ操作", "Wi-Fiの接続設定カード",
                 "設定のグループ一覧と下部検索", "カードパズルのクリア結果")
        screens = {}
        for fence in re.findall(r"^~~~toon\n(ui-mock:\n.*?)^~~~$", source, re.M | re.S):
            spec = aa.parse_figure(fence.encode(), input_format="toon")
            data = spec["data"]
            if data["title"] in names:
                screens[data["title"]] = data
                self.assertIsNone(CONTROLS.search(aa.figure_html(spec)))
                self.assertEqual(aa.validate_figure(spec), spec)
        self.assertEqual(set(screens), set(names))
        location, wifi, settings, puzzle = (screens[name] for name in names)
        self.assertEqual(location["chrome"], "phone")
        nav = next(part for part in location["parts"] if part["kind"] == "nav")
        self.assertEqual([item["label"] for item in nav["items"]], ["人", "端末", "持ち物", "自分"])
        self.assertEqual(nav["selected"], 2)
        self.assertTrue(any(part["kind"] == "fab" for part in location["parts"]))
        wifi_card = next(part for part in wifi["parts"] if part["kind"] == "card" and "parts" in part)
        self.assertTrue(next(part for part in wifi_card["parts"] if part["kind"] == "toggle")["on"])
        self.assertEqual(next(part for part in wifi_card["parts"] if part["kind"] == "rows")["items"][0]["text"], "デモ端末A")
        self.assertEqual(sum(part["kind"] == "card" and "parts" in part for part in settings["parts"]), 2)
        search = next(part for part in settings["parts"] if part["kind"] == "input")
        self.assertEqual((search["text"], search["leading"], search["trailing"]), ("検索", "🔍", "🎙"))
        self.assertEqual(puzzle["chrome"], "tv")
        cards = next(part for part in puzzle["parts"] if part["kind"] == "cells")
        self.assertEqual(cards["rows"][1], ["★", "★", "◆", "★", "★"])
        self.assertEqual(len(cards["chosen"]), 4)
        self.assertEqual(next(part for part in puzzle["parts"] if part.get("look") == "display")["text"], "1200 点")

    def test_every_documented_working_screen_is_drawn_on_the_page_and_in_a_terminal(self):
        try:
            import pysaiyanweboo as ui   # its blocks are the working parts; the library itself does not need it
            from pswlib import page as pagelib
        except ImportError:
            self.skipTest("pysaiyanweboo is not installed")
        source = (ROOT / "docs" / "ui-mock-screens.md").read_text(encoding="utf-8")
        fences = re.findall(r"^~~~toon\nblocks(\[.*?)^~~~$", source, re.M | re.S)
        self.assertEqual(len(fences), source.count("\n**👆 "))
        ids = [name for fence in fences for name in re.findall(r"^\s*id: (\S+)", fence, re.M)]
        self.assertEqual(sorted(ids), sorted(set(ids)))   # they can stand on one page
        for fence in fences:
            with self.subTest(screen=fence[:80]):
                self.assertNotIn("<script", pagelib.page_fence_html(fence))
                self.assertLessEqual(max(map(aa._cell_width, pagelib.page_fence_text(fence, width=80).splitlines())), 100)

    def test_the_near_screens_kept_apart_are_all_still_there(self):
        """🔁 The note that lists near screens kept apart names real screens, each row with a difference and a reason."""
        source = (ROOT / "docs" / "ui-mock-screens.md").read_text(encoding="utf-8")
        titles = set(re.findall(r"^  title: (.+)$", source, re.M))
        note = source.split("## 🔁 近いけれど別々に残した画面", 1)[1]
        rows = [[cell.strip() for cell in line.strip("|").split("|")] for line in note.splitlines() if line.startswith("| ") and "---" not in line][1:]
        self.assertGreaterEqual(len(rows), 20)
        for screen, near, difference, reason in rows:
            with self.subTest(screen=screen):
                self.assertEqual([name for name in [screen, *near.split("・")] if name not in titles], [])
                self.assertTrue(difference and reason)


if __name__ == "__main__":
    unittest.main()
