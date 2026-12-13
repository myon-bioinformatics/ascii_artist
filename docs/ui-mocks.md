# UI mocks

`ui-mock` is a typed figure kind (`ascii-artist-figure/1`) that draws a small
screen mock: a window with a title bar, a sticky note or a bare frame, holding up to
ten drawn parts (text, speech bubbles, an input field, buttons, a drop-down menu, a
checklist, grey placeholder lines, an image box and a chip). Nothing in it is a real
control: buttons and fields are `<span>`/`<div>`, never `<button>` or `<input>`, so a
screen reader never announces a control that cannot be used. The whole mock is one
image (`role="img"`) whose label is the title followed by every visible text in
reading order. The title is not shown on screen. Nothing blinks or types, and there
is no script, animation or transition. Like every kind in `FIGURE_KINDS`, it works as
an `ascii-figure` envelope and as a `toon` fence named `ui-mock`.

~~~toon
ui-mock:
  title: 許可の前に中身を確かめる（投稿の模型を再構成）
  chrome: window
  window_title: 確認
  parts[4]:
    - kind: text
      text: ファイルを書きかえます
    - kind: lines
      count: 3
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        許可,accent,cursor
    - kind: input
      text: 見本.png を添付
      icon: 🖼
~~~

The same figure as an envelope ([fixture](../tests/fixtures/permission-check-ui-mock.json)):

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "ui-mock",
  "data": {
    "title": "許可の前に中身を確かめる（投稿の模型を再構成）",
    "chrome": "window",
    "window_title": "確認",
    "parts": [
      {"kind": "text", "text": "ファイルを書きかえます"},
      {"kind": "lines", "count": 3},
      {"kind": "buttons", "items": [
        {"label": "やめる", "tone": "neutral"},
        {"label": "許可", "tone": "accent", "mark": "cursor"}]},
      {"kind": "input", "text": "見本.png を添付", "icon": "🖼"}
    ]
  }
}
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required. Not shown; it starts the image label. |
| `chrome` | `window` (default: a title bar with three decorative dots), `note` (a yellow sticky note) or `plain` (a dashed frame only). |
| `window_title` | Optional text in the title bar; only with `chrome: window`. |
| `parts` | 1 to 10 parts, drawn top to bottom. |

Each part has a `kind` and the fields of that kind:

| `kind` | Fields |
| --- | --- |
| `text` | `text`. |
| `bubble` | `text` and `side` (`left`, the default, or `right`). |
| `input` | Optional `text` and `icon` (1 or 2 characters). A round send dot sits at the right end. |
| `buttons` | `items`: 1 to 3 of `{label, tone, mark}`. `tone` is one of the six shared tones (default `neutral`); a toned button has a bolder label. `mark: cursor` adds a dashed outline and a ▶ to say "press here". |
| `menu` | `items`: 1 to 6 strings, shown as an open drop-down. `selected` is an item number from 1; that item is bold with a bar and a ✓ and also heads the menu. |
| `checklist` | `items`: 1 to 6 of `{text, checked}` (☑ or ☐). |
| `lines` | `count` 1 to 6 grey lines that stand in for text. |
| `image` | An image placeholder box (nothing is loaded). `broken: true` shows ✕ in a dashed box. Optional `text` under it. |
| `chip` | `text` in a small pill, such as ↺ 戻す. |

Every text is at most 120 characters and is HTML-escaped. More than 10 parts, 3
buttons, 6 menu items, 6 checklist items or 6 lines, an unknown `kind`, a `selected`
number outside the list, an unknown `chrome` and unknown fields raise `ValueError`.
An empty TOON cell means the field is not set, so a button row with an empty
`mark` cell is fine. Meaning never rests on colour alone: the pressed button has an
outline and ▶, the selected menu item has a bar and ✓, and checked items have ☑.
The note uses fixed dark text on yellow (`#3b3000` on `#fff3b0`, measured in the tests)
in both themes; the window and the plain frame follow the page theme.

## Inside a card board or still frames

A [card board](card-board.md) card can hold a `ui-mock` instead of a strip `diagram`
(not both), and a [still frames](still-frames.md) frame can have a `ui-mock` body. The
mock's title defaults to the card title or the frame label, and the figure writes
the mock CSS once however many mocks it holds.

~~~toon
card-board:
  title: 最初に知っておく使い方（言い換え）
  columns: 2
  numbered: true
  cards[2]:
    - id: new-chat
      title: 新しい仕事は新しい会話で
      lines[1]{text}:
        話がまざらないよう **会話を分ける**
      ui-mock:
        parts[2]:
          - kind: chip
            text: ＋新しく
          - kind: lines
            count: 2
    - id: ask-back
      title: わからない時は質問してもらう
      lines[1]{text}:
        前提が足りない時は **聞き返してもらう**
      ui-mock:
        chrome: note
        parts[1]:
          - kind: text
            text: わからない点は先に質問して
~~~

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "frames",
  "data": {
    "title": "入力の途中と送ったあと",
    "frames": [
      {"label": "入力の途中", "ui-mock": {"parts": [{"kind": "input", "text": "見やすく直して"}]}},
      {"label": "送ったあと", "ui-mock": {"parts": [
        {"kind": "bubble", "text": "見やすく直して", "side": "right"},
        {"kind": "bubble", "text": "この順で進めます"}]}}
    ]
  }
}
~~~

The Pages capture lane checks [the fixture](../tests/fixtures/permission-check-ui-mock.json),
a window with every part kind and long text, and a note, at 320, 360, 600 and
1280 px in both themes, for horizontal overflow, for the absence of real controls
and for the note's text contrast.

## Terminal (text and ANSI)

`figure_text(spec)` writes the title, then the mock as one box sized to its widest
part, so no terminal width is needed. A `window` box is rounded, with its
`window_title` in a bar above a rule (the three dots are left out); `note` is square and
`plain` dashed, as in HTML. Each part takes its own lines: a bubble is `「text」`
(right-aligned for `side: right`), an input `[ icon text ]`, buttons `[label]` in their
tone with `▶` before the one under the cursor, a menu its head with `▾` and then every
item (`✓` before the selected one), checklist items `☑` or `☐`, lines faint rules, an
image `[▨]` (`[✕]` when broken) and a chip `(text)`. Inside a card board, a frame, a bento card or a
hub centre the mock draws the same way, without repeating its title.
The box is measured in terminal cells, so an emoji such as 🖼 counts as two cells and the right
edge stays straight in a terminal that draws emoji wide.
