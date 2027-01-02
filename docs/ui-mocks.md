# UI mocks

`ui-mock` is a typed figure kind (`ascii-artist-figure/1`) that draws a small
screen mock: a window with a title bar, a phone, a browser, a dialog, a sticky note, a watch, a television,
a sheet of paper, a machine's panel or a bare frame, holding up to ten drawn parts (text, a status bar, an app bar, speech bubbles, an input field,
buttons, a drop-down menu, a checklist, grey placeholder lines, an image box, a chip,
and the [screen patterns](#screen-patterns): tabs, radio buttons, a breadcrumb, a
stepper, pagination, a switch, a slider, a progress bar, a rating, a toast, a labelled
field, list rows, a table, number tiles, a bottom navigation, an accordion, a divider, a card, a floating action button, a canvas, cells, priced lines, a timeline, bars, a sample barcode, columns, and the workshop figures: a chart, a formula, a code block, a flow and scaled boxes). Nothing in it is a real
control: buttons and fields are `<span>`/`<div>`, never `<button>` or `<input>`, so a
screen reader never announces a control that cannot be used. The one exception is by choice: `close: true` adds a working ✕ that takes the mock off the page (see [Fields](#fields)). The whole mock is one
image (`role="img"`) whose label is the title followed by every visible text in
reading order. The title is not shown on screen. Nothing blinks or types, and there
is no script, animation or transition. Like every kind in `FIGURE_KINDS`, it works as
an `ascii-figure` envelope and as a `toon` fence named `ui-mock`.

This file holds 132 copyable TOON examples, covering every part kind (including the workshop figures
`chart`, `formula`, `code`, `flow` and `box`, and a `table` with `foot` and `tones`) and every chrome.

**Looking for a screen to start from?** [ui-mock-screens.md](ui-mock-screens.md) holds 409 drawn screens and
184 working `blocks` screens in 12 genres (food, travel, health, public services, work, development, study,
games, appliances, people and money, the states every app has, and screens inside a conversation), each one a
TOON fence to copy.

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

## When a part must work

A mock only draws. When the reader has to press, choose or fill it in, write the
[PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo) `blocks` part
instead: a real control in native HTML and CSS, from the same TOON, in HTML and in a terminal.

Which real part stands for which mock is written in one place, the
[writing handbook](https://myon-bioinformatics.github.io/tools/#better-than-word?edit=handbook) (the 絵と本物 table,
checked there against both this file's parts and the real ones): every `kind` and `chrome` once, with what happens
when it is pressed, or 絵のまま where the picture is all there is. Three that are easy to miss: `tabs` keeps its
`look: segments`, `quantity` becomes a `tally` that keeps its total, and a `card` with `parts` becomes a `screen`
whose `close: true` or `close: fold` takes it away with no script.

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required. Not shown; it starts the image label. |
| `chrome` | `window` (default: a title bar with three decorative dots), `phone` (a narrow rounded screen with a notch), `browser` (dots and an address pill), `dialog` (a raised box with a ✕), `handheld` (a game handheld: a direction pad at the left, two round keys at the right and the parts on its screen; no title), `note` (a yellow sticky note), `watch` (a small round-cornered face), `tv` (a wide set with a thick bezel, for a screen on a wall or a departure board), `paper` (a torn-edged sheet, for a receipt or a ticket), `panel` (a machine's front with a name plate, for a kiosk or an appliance) or `plain` (a dashed frame only). |
| `window_title` | Optional text in the bar: the window title, the phone's screen title, the browser's address, the dialog's title or the panel's name plate. Not with the other frames. |
| `theme` | Optional `light` or `dark`, fixing the mock's own colours instead of following the page; `auto` is the same as leaving it out. Not with `note` or `paper`, whose colours are fixed. |
| `close` | Optional `true`: a working ✕ at the mock's upper right. Pressing it takes the whole mock off the page (a checkbox and CSS `:has()`, no script; reloading brings it back). It is the one real control a mock may have, and only when asked for: the mock is then a group holding the ✕ and the picture, and the picture keeps its label. A `dialog`'s drawn ✕ gives way to it. In a terminal the title is followed by ✕. |
| `parts` | 1 to 10 parts, drawn top to bottom. |

Each part has a `kind` and the fields of that kind:

| `kind` | Fields |
| --- | --- |
| `text` | `text`. Optional `look`: `muted` (small and faint, for a caption) or `heading` (larger and bold) or `display` (a very large number in the middle: a clock, a price, a queue number, a score). |
| `statusbar` | `time`, with up to 4 optional `icons` (1 or 2 characters each). |
| `appbar` | `title`, with optional `leading`, `avatar` and up to 3 `actions`; each symbol is 1 or 2 characters. |
| `bubble` | `text` and `side` (`left`, the default, or `right`). Optional `tone` fills the bubble; optional `reaction` (1 or 2 characters) sits as a badge at its lower corner. |
| `input` | Optional `text`, `leading` and `trailing` symbols (1 or 2 characters each). `icon` is the older spelling of `leading`; give only one of them. Without `trailing`, a round send dot sits at the right end. |
| `buttons` | `items`: 1 to 3 of `{label, tone, mark}`. `tone` is one of the six shared tones (default `neutral`); a toned button has a bolder label. `mark: cursor` adds a dashed outline and a ▶ to say "press here". |
| `menu` | `items`: 1 to 6 strings, shown as an open drop-down. `selected` is an item number from 1; that item is bold with a bar and a ✓ and also heads the menu. |
| `checklist` | `items`: 1 to 6 of `{text, checked}` (☑ or ☐). |
| `lines` | `count` 1 to 6 grey lines that stand in for text. |
| `image` | An image placeholder box (nothing is loaded). `broken: true` shows ✕ in a dashed box. Optional `text` under it. Optional `art`: 1 to 4 characters shown instead of 🖼, such as 웃웃웃 for three figures. Or line art from coordinates: `lines` (1 to 16 polylines, each a flat list of x,y pairs for 2 to 16 points) and `dots` (1 to 8 circles as x,y,radius), in any unit with y upward; they are scaled to fit and drawn in the text colour as one inline SVG, so the joints a simulation returns can be pasted as they are. `faces` (1 to 8, also x,y,radius) mark a head: here a plain circle inside `<g class="aa-mock-face">` with unit radius, where a host that owns a face drawing (PySaiyanWeBoo's round face) puts its own. `face_colors` names up to 8 parts of that host's face with a `#RRGGBB` each (PySaiyanWeBoo: `head`, `cheeks`, `eyes`, `mouth`); they reach the host as `--face-<part>` on the group, and the host says which names exist. `face_wear` names 1 to 4 things the faces have on (PySaiyanWeBoo: `glasses`, `sunglasses`, `brows`, `mustache`, `beard`, `hat`, `cap`, `crown`, `ribbon`; a name may carry the host's placement after a hyphen, as `hat-left` or `hat-eyes`); they reach the host as `data-wear`, and a worn item takes a `face_colors` entry too. In a terminal a face is 😃 on the cell of its centre, or the nearest emoji for what it wears (🤓 😎 🥸 🧔 🤠 🤴). `labels` (1 to 16 of `{x,y,text}`, at most 12 characters) writes words on line art, centred on their point: a place on a map, a room on a plan, a number on a dial. One of `art`, line art or `broken`. |
| `chip` | `text` in a small pill, such as ↺ 戻す. Chips written one after another flow in one row and wrap. `on: true` marks the chosen one (✓, a thick underlined pill); `tone` tints its edge (a LIVE or 解決済み label). |

### Contour frames and corner badges

Every part may also carry a contour drawn over its own outline and a badge
overlapping one corner. `frame` is `circle`, `oval`, `rounded` or `pill`;
optional `frame_tone` colours it with one of the six shared tones, and
`frame_offset` (0 to 2) holds a second ring off the first, as a face drawn
inside an oval contour is held by two rings. `badge` is `dot` (the unread
dot) or 1 or 2 characters, at `badge_at` `top-left` (the default),
`top-right` or `bottom-right`. On an `appbar` the frame and badge sit on the
avatar itself, so a round avatar with an unread dot at its upper left is
written on the appbar. A bubble's `reaction` stays as the lower-corner form
it already was. In a terminal the contour is a bracket pair (`()` for
circle and oval, `[]` for rounded, `<>` for pill, doubled when
`frame_offset` holds the second ring off) and the badge is a trailing mark
(`•` for the dot).

~~~toon
ui-mock:
  title: 文字絵の顔を楕円の輪郭で括る
  chrome: plain
  theme: dark
  parts[2]:
    - kind: image
      faces[1]:
        - [3]: 0,0,10
      frame: oval
      frame_tone: accent
      frame_offset: 2
    - kind: text
      text: 内側の顔と外側の輪郭の二重括り
      look: muted
~~~

~~~toon
ui-mock:
  title: チャット画面の円形アバターと吹き出しバッジ
  chrome: phone
  window_title: チャット
  parts[4]:
    - kind: appbar
      title: 相手
      avatar: 🙂
      frame: circle
      badge: dot
    - kind: bubble
      text: 再確認の結果をご報告します。詳細は本文のとおりです。
      side: left
      reaction: 👍
    - kind: input
      text: メッセージ
      frame: pill
    - kind: chip
      text: ホーム
      on: true
~~~

~~~toon
ui-mock:
  title: お知らせ画面の未読ドットとピル型タブ
  chrome: phone
  window_title: お知らせ
  theme: dark
  parts[5]:
    - kind: chip
      text: あなたへのお知らせ
      on: true
    - kind: chip
      text: 運営からのお知らせ
    - kind: bubble
      text: あなたのコメントが評価されました。
      side: left
      badge: dot
      badge_at: top-left
    - kind: bubble
      text: 投稿者Aさんに、あなたの貢献が感謝されました。
      side: left
      badge: dot
      badge_at: top-left
    - kind: chip
      text: ホーム
      on: true
~~~

### Screen patterns

These parts draw a common screen pattern so that a design can be tried as a picture
before any of it becomes a real display feature. `selected` is always an item number
from 1.

| `kind` | Fields |
| --- | --- |
| `tabs` | `items`: 2 to 5 strings. `selected` (default 1) is bold with a bar under it. `look: segments` draws the same row as a segmented control: the selected one bold in a bordered pill. |
| `radio` | `items`: 2 to 5 strings. `selected` is ◉, the others ○; with no `selected` none is chosen. |
| `breadcrumb` | `items`: 2 to 5 strings joined by ›; the last one is bold (the current page). |
| `stepper` | `items`: 2 to 5 step names in numbered circles. Steps before `selected` (default 1) show ✓; the selected one is bold with a thick ring. |
| `pagination` | `count` 2 to 9 pages between ‹ and ›. `selected` (default 1) has a thick border. |
| `toggle` | `text` and `on` (default false). The switch says オン with a filled knob at the right, or オフ with a hollow knob at the left in a dashed pill. |
| `quantity` | `text` and a whole `value` 0 to 999 between − and ＋: how many of a thing (items in a basket, tickets, copies). Optional `note` after the text, such as the unit price. |
| `slider` | `value` 0 to 100 on a track with a knob, the number at the right. Optional `text` above. |
| `progress` | `value` 0 to 100 as a filled bar with the percentage at the right. Optional `text` above. |
| `rating` | `value` 0 to 5 as ★ and ☆. Optional `text` after the stars. |
| `toast` | `text` in a notice with a bar in its `tone` (default `neutral`) and an optional `icon` (1 or 2 characters). |
| `field` | `label` above a field box with optional `text`, and an optional `note` under it. `invalid: true` makes the box dashed and puts ⚠ before the note. |
| `rows` | `items`: 1 to 8 of `{text, icon, note}`: a round icon (1 or 2 characters; an empty circle without one), the text, a small note at the right and ›. |
| `table` | `rows`: 2 to 8 rows of the same 2 to 5 cells; the first row is the header. Optional `foot`: one total row as wide as the table, under a rule. Optional `tones`: 1 to 24 of `{cell,tone}` tinting cells named by what they say or by place (`r2c3`), as in `cells`. A check, a cross or a before→after change is written in the cell itself (`✓→✓`, `6/12→12/12`). |
| `chart` | `series`: 1 to 6 of `{label, points}` with optional `tone` (a different one each by default) and `note` (the value under the cursor, say); `points` is a flat list of x,y pairs, 2 to 32 points. Optional `text` heading, `x_label` and `y_label`; the axis ends are the data range. `look: scatter` draws points instead of lines (1 point is enough). Optional `threshold: {value, label}` (a dashed line across at that y), `cursor: {value, label}` (a dashed line down at that x), `band: {from, to, label, tone}` (a shaded horizontal range, such as where a check fails), `diagonal: true` (the dashed y=x line) and `marks`: 1 to 8 of `{x,y,text}` naming points on the drawing. Axis labels are at most 24 characters and line, band and mark labels at most 12, so they stay inside the drawing. Values are drawn as given; nothing is fitted or judged. |
| `formula` | `text`: the formula in plain Unicode (`U(r) = Kq1q2/r + 4ε[(σ/r)^12 − (σ/r)^6]`). Optional `items`: 1 to 8 of `{label, value}` defining its symbols, and an optional `note`. |
| `code` | `lines`: 1 to 8 strings of at most 72 characters, drawn as monospace source. Optional `text` heading (the language or the file) and `tone`. |
| `flow` | `items`: 2 to 6 of `{text}` with optional `note`, `tone` and a 1-or-2-character `mark` (✓, ×), joined by arrows: a declared route, its evidence, the propositions made from it; or a past, adopted and candidate ancestor. |
| `box` | `items`: 1 to 4 of `{label, width, height}` with optional `note` and `tone`, drawn to scale against each other. A width or height of 0 is an empty dashed line, as in a 160×0 scrollport beside a 160×80 one. |
| `stats` | `items`: 1 to 4 of `{label, value}` as number tiles. |
| `nav` | `items`: 2 to 5 of `{label, icon}` as a bottom navigation; either field may stand alone, so an icon-only bar is fine. `selected` (default 1) is bold with a bar above it. |
| `accordion` | `items`: 1 to 5 of `{text, open}`. An open item shows ▾ and two grey lines; a closed one ▸. |
| `divider` | A rule, with optional `text` in its middle. |
| `select` | `items`: 1 to 3 strings, each a closed drop-down showing that value and ▾, after an optional `text` label. |
| `card` | `title`, with optional `text`, `note`, `action` and `tone`. Or a card that holds parts: `parts`, 1 to 6 parts of its own inside one bordered card (`columns` may stand in it; a card with parts may not, nor in its columns), as a card laid in a conversation, with an optional `title` in its bar and `close: true` drawing ✕ at the right of the bar: the card can be put away. A card with `parts` takes no `text`, `note`, `action` or `tone`. |
| `fab` | `icon`, with optional `label` and `tone`: a floating action button at the lower right. |
| `canvas` | `lines`: 1 to 8 strings of at most 48 characters, drawn as monospace art (a chart, a tank, a node graph), with optional caption `text` and `tone`. |
| `gallery` | `items`: 1 to 8 cards of `{title, note, art, tone}` in `columns` (1 to 4, default 2). Each card has a thumbnail showing `art` (default 🖼) with a border in its `tone`; `thumb: handheld` draws the thumbnail as a small handheld. |
| `cells` | `rows`: 1 to 10 rows of the same 1 to 12 cells (12 characters each; a whole number may stay unquoted; an empty cell is a gap): seats, a month, a timetable, a keypad, an inventory, a board. `header: true` makes the first row headings. `chosen` and `off` list cells by what they say (every such cell) or by place (`r2c3` is row 2, column 3); a chosen cell has a thick border and is bold, one that is off is dashed and struck through. `tones`: 1 to 24 of `{cell,tone}` tint cells named the same way. `look`: `keys` (large buttons) or `grid` (one ruled sheet). |
| `pairs` | `items`: 1 to 8 of `{label, value, look}`: a name, dots and a value at the right, as on a receipt. `look`: `total` (a rule above, larger and bold), `muted` or `strike` (the price before). |
| `timeline` | `items`: 1 to 8 of `{text, time, note, state}` from top to bottom: a parcel, a trip, an incident. `state` is `done` (✓), `now` (◉, bold) or `todo` (○). |
| `bars` | `items`: 1 to 8 of `{label, value, from, note, tone}`: a bar from `from` (default 0) that is `value` long, both whole numbers in a scale of 100, so it is a share, a level or a stretch of a plan. `note` is the real figure at the right (the percentage when left out). |
| `barcode` | A mark that stands for a code, with 見本 across it; no reader can read it. `look`: `bar` (default) or `qr`. Optional `text` under it. |
| `columns` | `items`: 2 to 4 of `{title, wide, parts}`, each with 1 to 6 parts of its own (not `columns`): a sidebar and its page, a board of lanes. They wrap when there is no room. |

A preview with its controls, and a grid of cards to check:

~~~toon
ui-mock:
  title: 棒人間のプレビューと操作パネル
  chrome: plain
  parts[5]:
    - kind: image
      art: 웃웃웃
    - kind: text
      text: 棒人間の構成プレビュー（標準 SVG による試作）
      look: muted
    - kind: tabs
      look: segments
      items[3]: 発光,カラー,白黒
    - kind: select
      text: 姿勢
      items[2]: 歩行,眼鏡
    - kind: slider
      text: Seed
      value: 21
~~~

~~~toon
ui-mock:
  title: 登録のダイアログ
  chrome: dialog
  window_title: アカウントを作る
  parts[5]:
    - kind: stepper
      items[3]: 入力,確認,完了
      selected: 2
    - kind: field
      label: メール
      text: myon@example
      note: 形式が正しくありません
      invalid: true
    - kind: toggle
      text: お知らせを受け取る
      on: true
    - kind: progress
      text: 入力の進み具合
      value: 60
    - kind: buttons
      items[2]{label,tone,mark}:
        戻る,neutral,
        次へ,accent,cursor
~~~

A phone chat screen, approximated rather than reproduced:

~~~toon
ui-mock:
  title: Museとのチャット画面
  chrome: phone
  theme: dark
  parts[9]:
    - kind: statusbar
      time: "21:08"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      avatar: ◯
      title: Muse
      actions[2]: 📞,🎁
    - kind: bubble
      text: 上昇傾向、要観察です
      reaction: ❤️
    - kind: bubble
      side: right
      tone: info
      text: 全緑の3件をマージする
    - kind: bubble
      text: その3件は並行でマージ済みでした
      reaction: 👍
    - kind: divider
      text: 午後8:24
    - kind: bubble
      text: 20:42再確認: オープンPR 0件・純Issue 1件です🎉
    - kind: input
      leading: ＋
      text: メッセージ
      trailing: 🎙
    - kind: nav
      items[5]{label,icon}:
        ,💬
        ,📄
        ,💡
        ,☑
        ,◯
~~~

The same parts draw other screens. A settings screen:

~~~toon
ui-mock:
  title: 設定画面
  chrome: phone
  theme: light
  parts[6]:
    - kind: statusbar
      time: "21:08"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ‹
      title: 設定
      actions[1]: 🔍
    - kind: rows
      items[3]{text,icon,note}:
        プロフィール,◯,
        通知,🔔,オン
        ストレージ,▦,62%
    - kind: toggle
      text: ダークテーマ
      on: true
    - kind: slider
      text: 文字サイズ
      value: 60
    - kind: nav
      selected: 5
      items[5]{label,icon}:
        ,💬
        ,📄
        ,💡
        ,☑
        ,⚙
~~~

A small dashboard:

~~~toon
ui-mock:
  title: 進捗ダッシュボード
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 進捗
      actions[1]: ↻
    - kind: stats
      items[3]{label,value}:
        オープンPR,"0"
        純Issue,"1"
        全緑,"3"
    - kind: progress
      text: 今週の目標
      value: 75
    - kind: gallery
      columns: 2
      items[2]{title,note,art,tone}:
        CI,中央値 6.28分,◷,info
        Pages,最大 11.38分,▦,success
    - kind: toast
      icon: ✓
      tone: success
      text: 計測を更新しました
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        進捗,▦
        通知,🔔
        設定,⚙
~~~

A feed, a player and a map search:

~~~toon
ui-mock:
  title: フィード画面
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ☰
      title: ホーム
      actions[1]: 🔔
    - kind: input
      leading: 🔍
      text: 検索
      trailing: 🎙
    - kind: card
      title: UIモックを作りました
      text: チャット・設定・進捗画面をTOONで描けます
      note: 3分前
      action: 開く
      tone: info
    - kind: card
      title: CI計測
      text: Pages中央値 6.28分、最大 11.38分
      note: 20:13
      action: 詳細
      tone: success
    - kind: fab
      icon: ＋
      label: 投稿
      tone: accent
    - kind: nav
      items[5]{label,icon}:
        ,⌂
        ,🔍
        ,🔔
        ,✉
        ,◯
~~~

~~~toon
ui-mock:
  title: 音楽プレイヤー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ⌄
      title: 再生中
      actions[1]: ⋯
    - kind: image
      art: ♪
      text: 夜のドライブ
    - kind: text
      text: Muse Ensemble
      look: muted
    - kind: slider
      text: 1:24 / 3:40
      value: 38
    - kind: buttons
      items[3]{label,tone,mark}:
        ⏮,neutral,
        ▶,accent,cursor
        ⏭,neutral,
    - kind: rating
      value: 5
      text: お気に入り
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        ホーム,⌂
        再生,♪
        一覧,☰
        設定,⚙
~~~

~~~toon
ui-mock:
  title: 地図検索
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ‹
      title: 近くを探す
      actions[1]: ◎
    - kind: input
      leading: 🔍
      text: カフェ
      trailing: 🎙
    - kind: image
      art: ⌖
      text: 現在地の周辺
    - kind: rows
      items[3]{text,icon,note}:
        青いカフェ,☕,120m
        駅前ベーカリー,🥐,300m
        公園,🌳,450m
    - kind: chip
      text: 営業中だけ
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        ホーム,⌂
        地図,⌖
        保存,★
        設定,⚙
~~~

A calendar, a profile, shopping, a sign-in form, notifications and onboarding:

~~~toon
ui-mock:
  title: カレンダー
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 12月
      actions[2]: 🔍,＋
    - kind: tabs
      look: segments
      selected: 3
      items[3]: 月,火,水
    - kind: stats
      items[3]{label,value}:
        月,"22"
        火,"23"
        水,"24"
    - kind: divider
      text: 今日
    - kind: rows
      items[3]{text,icon,note}:
        "09:00 朝会",◷,30分
        "13:00 設計レビュー",✎,会議室A
        "19:00 夕食",🍽,家族
    - kind: fab
      icon: ＋
      label: 予定
      tone: accent
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        今日,◷
        月,▦
        検索,🔍
        設定,⚙
~~~

~~~toon
ui-mock:
  title: プロフィール
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: プロフィール
      actions[1]: ⋯
    - kind: image
      art: ◯
      text: 妙本
    - kind: text
      text: "@myon · 東京"
      look: muted
    - kind: stats
      items[3]{label,value}:
        投稿,"128"
        フォロー,"64"
        フォロワー,"256"
    - kind: buttons
      items[2]{label,tone,mark}:
        フォローする,accent,cursor
        メッセージ,neutral,
    - kind: rows
      items[3]{text,icon,note}:
        投稿,▤,128件
        保存,★,32件
        設定,⚙,
    - kind: nav
      selected: 4
      items[4]{label,icon}:
        ホーム,⌂
        検索,🔍
        通知,🔔
        自分,◯
~~~

~~~toon
ui-mock:
  title: 買い物
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ‹
      title: ストア
      actions[1]: 🛒
    - kind: input
      leading: 🔍
      text: 商品を検索
      trailing: 🎙
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        ノート,¥480,▤,info
        ペン,¥220,✎,accent
        マグ,¥980,☕,warning
        バッグ,"¥2,400",👜,success
    - kind: card
      title: 合計 ¥4,080
      text: 4点 · 送料無料
      action: 購入へ
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        カートを見る,accent,cursor
        あとで買う,neutral,
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        ストア,🛍
        検索,🔍
        カート,🛒
        自分,◯
~~~

~~~toon
ui-mock:
  title: ログイン
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: ログイン
    - kind: image
      art: ✦
      text: Muse
    - kind: input
      leading: ✉
      text: メールアドレス
    - kind: input
      leading: 🔒
      text: パスワード
      trailing: 👁
    - kind: toggle
      text: ログイン状態を保持
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        ログイン,accent,cursor
        パスワードを忘れた,neutral,
    - kind: divider
      text: または
~~~

~~~toon
ui-mock:
  title: 通知一覧
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ‹
      title: 通知
      actions[1]: ✓
    - kind: tabs
      look: segments
      selected: 1
      items[3]: すべて,未読,メンション
    - kind: rows
      items[4]{text,icon,note}:
        PR #288のCIが完了,✓,2分前
        新しいコメント,💬,15分前
        CI中央値が改善,📉,1時間前
        週次レポート,▤,昨日
    - kind: toggle
      text: プッシュ通知（音あり）
      on: true
    - kind: toggle
      text: 夜間モード 21:30–06:30
      on: false
    - kind: nav
      selected: 3
      items[4]{label,icon}:
        ホーム,⌂
        検索,🔍
        通知,🔔
        自分,◯
~~~

~~~toon
ui-mock:
  title: はじめに
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      title: ようこそ
      actions[1]: ✕
    - kind: image
      art: ✦
      text: できること
    - kind: text
      text: 画面の構造をTOONで書くと、HTMLと端末の両方に描けます。
    - kind: tabs
      look: segments
      selected: 2
      items[3]: "1","2","3"
    - kind: buttons
      items[2]{label,tone,mark}:
        次へ,accent,cursor
        あとで,neutral,
    - kind: nav
      items[3]{label,icon}:
        紹介,✦
        設定,⚙
        開始,▶
~~~

Screens from technical reports and simulations — a CI reuse card, a manual
frame, simulators with sliders and a canvas, an interval graph, a workflow
editor and an image workshop:

~~~toon
ui-mock:
  title: 観測結果の再利用
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ☰
      title: CI成果物
      actions[1]: ⋯
    - kind: text
      text: Python 3.12
      look: heading
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        producer 1,観測1回→4試験,⚙,success
        producer 2,観測1回→3試験,⚙,success
        producer 3,観測1回→3試験,⚙,success
        producer 4,観測1回→2試験,⚙,success
    - kind: text
      text: Python 3.15
      look: heading
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        producer 1,観測1回→4試験,⚙,success
        producer 2,観測1回→3試験,⚙,success
        producer 3,観測1回→3試験,⚙,success
        producer 4,観測1回→2試験,⚙,success
    - kind: card
      title: "24 → 8回"
      text: 66.7%の観測回数削減
      note: 試験ごとに観測する場合との比較
      tone: success
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
~~~

~~~toon
ui-mock:
  title: 操作マニュアル
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 操作マニュアルの表示例
      actions[1]: ⋯
    - kind: canvas
      lines[4]: "┌──────────────┐","│ ● ● ●        │","│ 変換が完了   │","└──────────────┘"
      text: 操作フレーム
      tone: info
    - kind: text
      text: 結果の確認
      look: heading
    - kind: card
      title: チャットによる補足
      text: 「変換が正常に完了しました」
      tone: accent
    - kind: stepper
      selected: 3
      items[3]: 選択,実行,完了
    - kind: rows
      items[3]{text,icon,note}:
        操作マニュアル,▤,操作画面／手順・注意点
        物理シミュレーション,◉,物体の運動／速度・位置
        チャット,💬,対話の進行／解説・実行結果
~~~

~~~toon
ui-mock:
  title: ろ材シミュレータ
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 流動性ろ材 vs ロールろ材
      actions[1]: ⋯
    - kind: buttons
      items[2]{label,tone,mark}:
        流動性ろ材（エア循環）,neutral,
        ロールろ材（固定式）,info,cursor
    - kind: buttons
      items[2]{label,tone,mark}:
        🧽 週1掃除（リセット）,neutral,
        ⏸ 一時停止,neutral,
    - kind: slider
      text: "エアレーション流量: 12 L/min"
      value: 55
    - kind: slider
      text: "フン・給餌負荷: 10 g/日"
      value: 42
    - kind: canvas
      lines[4]: "  ·  ·    ┃┃┃┃┃"," · · ·    ┃┃┃┃┃","  ·  ·    ┃┃┃┃┃","━━━━━━━━━━━━━━━━"
      text: Day 6.5
      tone: info
    - kind: stats
      items[4]{label,value}:
        蓄積ゴミ (g),"11.0"
        目詰まり率,22%
        硝化効率,74%
        水質状態,良好
    - kind: input
      leading: ＋
      text: Ask anything
      trailing: ➤
~~~

~~~toon
ui-mock:
  title: ばねシミュレーション
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 重ねた2物体の分離と再衝突
      actions[1]: ▶
    - kind: slider
      text: "ばね定数 k: 40 N/m"
      value: 30
    - kind: slider
      text: "質量 m (各): 1.0 kg"
      value: 25
    - kind: canvas
      lines[4]: "   ╭──╮     ╭──╮","  ╱    ╲   ╱    ╲","─╱──────╲─╱──────╲─","    ╰──╯     ╰──╯"
      text: 自然長 x=0 m ／ 衝突 t=T
      tone: warning
    - kind: stats
      items[4]{label,value}:
        分離位置,x = 0 m
        単振動周期 T,0.99 s
        分離初速,4.87 m/s
        必要縮み量,1.68 m
    - kind: buttons
      items[2]{label,tone,mark}:
        ▶ 再生,info,cursor
        ↺ リセット,neutral,
    - kind: input
      leading: ＋
      text: Ask anything
      trailing: ➤
~~~

~~~toon
ui-mock:
  title: 区間付きグラフ
  chrome: phone
  theme: dark
  parts[5]:
    - kind: appbar
      leading: ☰
      title: 区間付きグラフの概念図
      actions[1]: ⋯
    - kind: canvas
      lines[5]: "区間1    区間2    区間3","●  ●    ●  ●    ●  ●","└─┬┘┄┄●┄┄└─┬┘","  ├┤      ├┤      ├┤","●  ●    ●  ●    ●  ●"
      text: 区間で接続関係が変化する
      tone: warning
    - kind: text
      text: 辺が有効となる区間を持つグラフ
    - kind: rows
      items[3]{text,icon,note}:
        区間指定による部分グラフ抽出,◉,
        グラフのスナップショットと差分,▤,
        変更された辺に関係する部分だけ再計算,⚙,
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
~~~

~~~toon
ui-mock:
  title: 水循環シミュレーション
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: 🪄
      title: 4次元ポケットシミュレーション
      actions[1]: ⋮
    - kind: buttons
      items[3]{label,tone,mark}:
        📁 開く,neutral,
        ▶ 再生,info,cursor
        ⏸ 一時停止,neutral,
    - kind: card
      title: 🌊 物理 ／ 流体・水循環
      tone: info
    - kind: canvas
      lines[4]: "┌────┐  ┌────┐  ┌────┐","│████│→ │    │→ │    │","│████│  │██  │  │█   │","└────┘  └────┘  └────┘"
      text: 供給槽 → 観察槽 → 回収槽
      tone: info
    - kind: buttons
      items[3]{label,tone,mark}:
        2D,neutral,cursor
        3D,neutral,
        📈 履歴,neutral,
    - kind: rows
      items[3]{text,icon,note}:
        実験条件・パラメータ,🎛,
        観測結果・保存則・解析解との差,📊,
        計算・描画の提供元,🧩,
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
~~~

~~~toon
ui-mock:
  title: ダニエル電池
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 🔋 ダニエル電池の素焼き板
      actions[1]: ⋯
    - kind: text
      text: SSIS（Nernst起電力）＋ FFSS（整数イオン保存）
      look: muted
    - kind: canvas
      lines[4]: "Zn ┃ · SO4 ┊ Cu · ┃ Cu","   ┃  ·    ┊  ·   ┃","   ┃ · Zn  ┊ Cu · ┃","   ┗━━━━━━━┷━━━━━━┛"
      text: Zn (-) ／ 素焼き板 ／ Cu (+)
      tone: warning
    - kind: buttons
      items[3]{label,tone,mark}:
        🧱 素焼き板（イオン通過）,info,cursor
        🚧 イオンを通さない壁,neutral,
        🌊 仕切りなし,neutral,
    - kind: buttons
      items[1]{label,tone,mark}:
        ↺ リセット,neutral,
    - kind: stats
      items[2]{label,value}:
        外部電流,持続
        起電力,1.10 V
    - kind: input
      leading: ＋
      text: Ask anything
      trailing: ➤
~~~

~~~toon
ui-mock:
  title: ワークフロー編集
  chrome: browser
  theme: dark
  window_title: workflow.example
  parts[5]:
    - kind: appbar
      leading: ☰
      title: AI Agent workflow
      actions[2]: ▶,⋯
    - kind: canvas
      lines[5]: "[フォーム] ── [AI Agent] ──◇ 管理者?","                  ┊  true ─ [Slack追加]","                  ┊  false ─ [Slack更新]","        ◯モデル  ◯メモリ  ◯ツール","        Anthropic Postgres Entra/Jira"
      text: ノードと接続
      tone: info
    - kind: rows
      items[3]{text,icon,note}:
        Chat Model,AI,Anthropic
        Memory,🧠,Postgres
        Tool,🧩,Entra ID／Jira
    - kind: chip
      text: Logs
    - kind: nav
      items[4]{label,icon}:
        編集,✎
        実行,▶
        ログ,▤
        設定,⚙
~~~

~~~toon
ui-mock:
  title: 画像工房
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 🖼 画像工房
      actions[2]: 📁,⚙
    - kind: card
      title: HTML変換・形式変換・検証
      text: HTML → Markdown ／ CSV・JSON・Office形式
      tone: info
    - kind: canvas
      lines[4]: "┌┄┄┄┄┄┄┄┄┄┄┄┄┄┄┐  ☀","┊    ╱╲        ╱╲  ┊","┊   ╱  ╲      ╱  ╲ ┊","└┄┄┄┄┄┄┄┄┄┄┄┄┄┄┘"
      text: 画像編集・スライド・GIF・図表
      tone: success
    - kind: nav
      items[5]{label,icon}:
        文字,T
        図形,△
        画像,🖼
        戻す,↩
        重ね,☰
    - kind: text
      text: 目標構成の模式図。現時点の公開画面ではありません。
      look: muted
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
~~~

A seasonal dashboard combining the newer parts — status bar, app bar, canvas,
stats, card, reaction and icon navigation:

~~~toon
ui-mock:
  title: 艦隊の朝
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "08:19"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      title: 🎄 艦隊の朝
      actions[1]: 🎁
    - kind: canvas
      lines[5]: "    ★","   /|\\","  /*|*\\"," /*/|\\*\\","   |||"
      text: 12月25日
      tone: success
    - kind: stats
      items[3]{label,value}:
        オープンPR,"0"
        純Issue,"1"
        ドラフト,"0"
    - kind: card
      title: 親 #715
      text: producer receiptは964ケースで確認済み
      note: 自然な部分再実行待ち
      tone: info
    - kind: bubble
      text: メリークリスマス。キューは静かです
      reaction: 🎁
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
    - kind: nav
      items[4]{label,icon}:
        朝,☀️
        PR,🔀
        CI,🧪
        図,🎨
~~~

Everyday screens in the same vocabulary — weather, banking, transit, video,
mail, tasks, health and a recipe:

~~~toon
ui-mock:
  title: 天気
  chrome: phone
  theme: light
  parts[7]:
    - kind: statusbar
      time: "07:30"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      title: 名古屋市
      actions[1]: 🔍
    - kind: canvas
      lines[3]: "    ☀","  ╲ │ ╱"," ── ◯ ──"
      text: 晴れ
      tone: warning
    - kind: stats
      items[4]{label,value}:
        現在,8℃
        最高,14℃
        最低,3℃
        降水,10%
    - kind: rows
      items[3]{text,icon,note}:
        "09:00 晴れ",☀,10℃
        "12:00 晴れ",☀,14℃
        "15:00 曇り",☁,13℃
    - kind: card
      title: 洗濯指数
      text: よく乾きます
      tone: success
    - kind: nav
      items[3]{label,icon}:
        今日,☀
        週間,▦
        地図,⌖
~~~

~~~toon
ui-mock:
  title: 銀行
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 残高照会
      actions[1]: 🔔
    - kind: card
      title: 普通預金
      text: "¥128,400"
      note: "****1234"
      tone: info
    - kind: buttons
      items[3]{label,tone,mark}:
        振込,info,cursor
        振替,neutral,
        入出金,neutral,
    - kind: text
      text: 最近の取引
      look: heading
    - kind: rows
      items[3]{text,icon,note}:
        給与,＋,"¥240,000"
        家賃,－,"¥72,000"
        電気料金,－,"¥6,820"
    - kind: toast
      icon: ✓
      text: 本人確認済み
      tone: success
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        振込,⇄
        カード,▭
        設定,⚙
~~~

~~~toon
ui-mock:
  title: 乗り換え案内
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 経路検索
      actions[1]: ⋯
    - kind: input
      leading: ◯
      text: 名古屋
      trailing: ⇄
    - kind: input
      leading: ◎
      text: 金山
      trailing: ☆
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 今すぐ,時刻指定,終電
    - kind: card
      title: "08:12 → 08:19"
      text: JR中央線・7分・1駅
      note: 乗り換えなし
      action: 詳細
      tone: success
    - kind: rows
      items[2]{text,icon,note}:
        "08:18 → 08:25",🚃,7分
        "08:24 → 08:31",🚃,7分
    - kind: nav
      items[3]{label,icon}:
        経路,🚃
        時刻表,◷
        保存,☆
~~~

~~~toon
ui-mock:
  title: 動画
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 動画
      actions[2]: 🔍,⋯
    - kind: canvas
      lines[3]: "┌──────────────┐","│      ▶       │","└──────────────┘"
      text: "12:34"
      tone: accent
    - kind: slider
      text: "03:21 / 12:34"
      value: 27
    - kind: text
      text: TOONで画面を描く
      look: heading
    - kind: rows
      items[2]{text,icon,note}:
        妙本チャンネル,◯,登録者 1.2万人
        コメント,💬,"128件"
    - kind: buttons
      items[3]{label,tone,mark}:
        👍 高評価,neutral,cursor
        共有,neutral,
        保存,neutral,
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        検索,🔍
        登録,▭
        自分,◯
~~~

~~~toon
ui-mock:
  title: メール
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 受信トレイ
      actions[2]: 🔍,⋯
    - kind: input
      leading: 🔍
      text: メールを検索
    - kind: rows
      items[4]{text,icon,note}:
        CI完了のお知らせ,✓,"09:12"
        会議資料の共有,📎,"08:40"
        領収書,🧾,昨日
        週次レポート,▤,昨日
    - kind: chip
      text: 未読 3件
    - kind: fab
      icon: ✎
      label: 作成
      tone: accent
    - kind: nav
      items[3]{label,icon}:
        受信,✉
        送信,➤
        設定,⚙
~~~

~~~toon
ui-mock:
  title: タスク
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 今日のタスク
      actions[1]: ⋯
    - kind: progress
      text: 5件中3件完了
      value: 60
    - kind: checklist
      items[5]{text,checked}:
        朝の棚卸し,true
        PR確認,true
        CI計測,true
        作例追加,false
        週次整理,false
    - kind: card
      title: 次の予定
      text: "14:00 設計レビュー"
      tone: warning
    - kind: fab
      icon: ＋
      label: 追加
      tone: accent
    - kind: nav
      items[3]{label,icon}:
        今日,☑
        予定,▦
        設定,⚙
    - kind: input
      leading: ＋
      text: タスクを追加
      trailing: ➤
~~~

~~~toon
ui-mock:
  title: 健康
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 今日の活動
      actions[1]: ⋯
    - kind: canvas
      lines[3]: "   ╭───╮","  │ 72% │","   ╰───╯"
      text: 目標まであと少し
      tone: success
    - kind: stats
      items[4]{label,value}:
        歩数,"7,240"
        距離,5.1km
        消費,320kcal
        睡眠,7.2h
    - kind: progress
      text: 歩数目標
      value: 72
    - kind: rows
      items[3]{text,icon,note}:
        心拍,❤️,68 bpm
        血圧,◉,118/76 mmHg
        体重,⚖,62.4kg
    - kind: card
      title: 週間サマリー
      text: 先週より歩数が12%増えています
      tone: info
    - kind: nav
      items[3]{label,icon}:
        今日,❤️
        記録,▤
        設定,⚙
~~~

~~~toon
ui-mock:
  title: レシピ
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 味噌汁
      actions[2]: ♡,⋯
    - kind: image
      art: 🍲
      text: 豆腐とわかめの味噌汁
    - kind: stats
      items[3]{label,value}:
        時間,15分
        人数,2人分
        熱量,84kcal
    - kind: text
      text: 材料
      look: heading
    - kind: checklist
      items[4]{text,checked}:
        豆腐 150g,true
        わかめ 5g,true
        味噌 大さじ2,false
        だし 400ml,false
    - kind: stepper
      selected: 2
      items[3]: 下ごしらえ,煮る,味付け
    - kind: buttons
      items[2]{label,tone,mark}:
        調理開始,accent,cursor
        買い物リスト,neutral,
~~~

Design-work screens — a design system, palette, type scale, components,
dark mode, responsive layout, accessibility, motion, grid, icons, brand and
a prototype flow:

~~~toon
ui-mock:
  title: デザインシステム
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: Design System
      actions[1]: 🔍
    - kind: stats
      items[4]{label,value}:
        Components,"48"
        Tokens,"126"
        Icons,"96"
        Patterns,"18"
    - kind: rows
      items[4]{text,icon,note}:
        色,🎨,Palette
        文字,Ａ,Typography
        部品,▦,Components
        動き,〜,Motion
    - kind: card
      title: Button / Primary
      text: 角丸12px・高さ48px・余白16px
      tone: info
    - kind: buttons
      items[2]{label,tone,mark}:
        Primary,accent,cursor
        Secondary,neutral,
    - kind: progress
      text: 移行率
      value: 82
    - kind: toast
      icon: ✓
      text: v2.4を公開しました
      tone: success
    - kind: nav
      items[3]{label,icon}:
        概要,⌂
        部品,▦
        設定,⚙
~~~

~~~toon
ui-mock:
  title: カラーパレット
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: カラー
      actions[1]: ⋯
    - kind: gallery
      columns: 4
      items[8]{art,title}:
        🟦,Primary
        🟩,Success
        🟨,Warning
        🟥,Danger
        🟪,Accent
        ⬛,Text
        ⬜,Surface
        🩶,Muted
    - kind: rows
      items[4]{text,icon,note}:
        Primary,🟦,"#2563EB"
        Success,🟩,"#16A34A"
        Warning,🟨,"#D97706"
        Danger,🟥,"#DC2626"
    - kind: card
      title: コントラスト
      text: 本文との比 7.2:1
      note: WCAG AAA
      tone: success
    - kind: tabs
      look: segments
      selected: 1
      items[2]: ライト,ダーク
    - kind: buttons
      items[2]{label,tone,mark}:
        トークンをコピー,accent,cursor
        書き出し,neutral,
    - kind: nav
      items[3]{label,icon}:
        色,🎨
        文字,Ａ
        部品,▦
~~~

~~~toon
ui-mock:
  title: タイポグラフィ
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 文字
      actions[1]: ⋯
    - kind: text
      text: 見出し Display 32px
      look: heading
    - kind: text
      text: 見出し Title 24px
      look: heading
    - kind: text
      text: 本文 Body 16px。行間は1.6倍で、長文でも読みやすくします。
    - kind: rows
      items[4]{text,icon,note}:
        Display,Ａ,32px / Bold
        Title,Ａ,24px / Bold
        Body,Ａ,16px / Regular
        Caption,Ａ,12px / Regular
    - kind: slider
      text: 文字サイズ 16px
      value: 50
    - kind: card
      title: 最小サイズ
      text: 本文は14px未満にしません
      tone: warning
~~~

~~~toon
ui-mock:
  title: コンポーネント
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: Button
      actions[1]: ⋯
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 通常,押下,無効
    - kind: buttons
      items[3]{label,tone,mark}:
        Primary,accent,cursor
        Secondary,neutral,
        Danger,danger,
    - kind: toggle
      text: アイコン付き
      "on": true
    - kind: toggle
      text: 全幅
      "on": false
    - kind: slider
      text: 角丸 12px
      value: 60
    - kind: rows
      items[3]{text,icon,note}:
        高さ,↕,48px
        左右余白,↔,16px
        最小幅,▭,96px
    - kind: toast
      icon: ✓
      text: 仕様を保存しました
      tone: success
    - kind: nav
      items[3]{label,icon}:
        部品,▦
        仕様,▤
        履歴,◷
~~~

~~~toon
ui-mock:
  title: ダークモード比較
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: テーマ
      actions[1]: ⋯
    - kind: tabs
      look: segments
      selected: 2
      items[3]: ライト,自動,ダーク
    - kind: card
      title: ライト
      text: 白地に濃い文字
      tone: neutral
    - kind: card
      title: ダーク
      text: 黒地に明るい文字
      tone: info
    - kind: rows
      items[3]{text,icon,note}:
        背景,◐,"#111827"
        表面,▭,"#1F2937"
        文字,Ａ,"#F9FAFB"
    - kind: toggle
      text: システム設定に従う
      "on": true
    - kind: buttons
      items[1]{label,tone,mark}:
        適用,accent,cursor
~~~

~~~toon
ui-mock:
  title: レスポンシブ
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: レイアウト
      actions[1]: ⋯
    - kind: tabs
      look: segments
      selected: 1
      items[3]: スマホ,タブレット,PC
    - kind: canvas
      lines[4]: "┌──────────┐","│  Header  │","├────┬─────┤","│Nav │Main │"
      text: 2カラム
      tone: info
    - kind: stats
      items[3]{label,value}:
        幅,390px
        列,"2"
        余白,16px
    - kind: slider
      text: 画面幅
      value: 35
    - kind: rows
      items[3]{text,icon,note}:
        "〜599px",📱,1カラム
        "600〜1023px",▭,2カラム
        "1024px〜",🖥,3カラム
    - kind: toast
      icon: ✓
      text: 折り返しなし
      tone: success
~~~

~~~toon
ui-mock:
  title: アクセシビリティ
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: チェック
      actions[1]: ⋯
    - kind: progress
      text: 達成率
      value: 88
    - kind: checklist
      items[5]{text,checked}:
        コントラスト比,true
        タップ領域44px以上,true
        代替テキスト,true
        フォーカス表示,true
        動きの軽減,false
    - kind: card
      title: 要対応
      text: アニメーションを止める設定を追加
      tone: warning
    - kind: toggle
      text: 大きな文字
      "on": false
    - kind: toggle
      text: 動きを減らす
      "on": true
    - kind: buttons
      items[1]{label,tone,mark}:
        再検査,accent,cursor
    - kind: nav
      items[3]{label,icon}:
        検査,✓
        履歴,◷
        設定,⚙
~~~

~~~toon
ui-mock:
  title: モーション
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: アニメーション
      actions[1]: ▶
    - kind: canvas
      lines[3]: "● ──────▶ ○","  ease-out","0ms    240ms"
      text: 画面遷移
      tone: accent
    - kind: slider
      text: 時間 240ms
      value: 48
    - kind: tabs
      look: segments
      selected: 2
      items[3]: linear,ease,ease-out
    - kind: rows
      items[3]{text,icon,note}:
        遷移,→,240ms
        開閉,↕,180ms
        押下,●,90ms
    - kind: toggle
      text: 動きを減らす
      "on": false
    - kind: buttons
      items[2]{label,tone,mark}:
        再生,accent,cursor
        保存,neutral,
~~~

~~~toon
ui-mock:
  title: グリッド
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: グリッド
      actions[1]: ⋯
    - kind: canvas
      lines[4]: "│▓│ │▓│ │▓│ │▓│","│▓│ │▓│ │▓│ │▓│","│▓│ │▓│ │▓│ │▓│","│▓│ │▓│ │▓│ │▓│"
      text: 4カラム
      tone: info
    - kind: stats
      items[4]{label,value}:
        列,"4"
        溝,16px
        余白,20px
        基準,8px
    - kind: slider
      text: 溝 16px
      value: 40
    - kind: toggle
      text: ガイド表示
      "on": true
    - kind: rows
      items[3]{text,icon,note}:
        余白,↔,8pxの倍数
        角丸,◜,4pxの倍数
        高さ,↕,8pxの倍数
    - kind: buttons
      items[1]{label,tone,mark}:
        適用,accent,cursor
~~~

~~~toon
ui-mock:
  title: アイコン一覧
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ‹
      title: アイコン
      actions[1]: 🔍
    - kind: input
      leading: 🔍
      text: アイコンを検索
    - kind: gallery
      columns: 4
      items[8]{art,title}:
        ⌂,home
        🔍,search
        🔔,bell
        ⚙,gear
        ♡,heart
        ☆,star
        ✉,mail
        ▦,grid
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 線,塗り,両方
    - kind: rows
      items[2]{text,icon,note}:
        サイズ,▭,24×24px
        線幅,─,2px
    - kind: nav
      items[3]{label,icon}:
        一覧,▦
        色,🎨
        文字,Ａ
~~~

~~~toon
ui-mock:
  title: ブランド
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: ブランド
      actions[1]: ⋯
    - kind: image
      art: ◉
      text: ロゴ
    - kind: gallery
      columns: 4
      items[4]{art,title}:
        🟦,主色
        🟩,副色
        ⬛,文字
        ⬜,背景
    - kind: rows
      items[3]{text,icon,note}:
        余白,▭,ロゴ高さの半分
        最小幅,↔,24px
        禁止,⊘,変形・影・回転
    - kind: card
      title: トーン
      text: 簡潔で、具体的で、親しみやすく
      tone: info
    - kind: buttons
      items[2]{label,tone,mark}:
        素材を書き出し,accent,cursor
        ガイドライン,neutral,
    - kind: nav
      items[3]{label,icon}:
        ロゴ,◉
        色,🎨
        文字,Ａ
~~~

~~~toon
ui-mock:
  title: プロトタイプ
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 画面遷移
      actions[1]: ▶
    - kind: stepper
      selected: 2
      items[4]: 一覧,詳細,入力,完了
    - kind: canvas
      lines[3]: "一覧 ─▶ 詳細","          │","完了 ◀─ 入力"
      text: 4画面
      tone: accent
    - kind: rows
      items[4]{text,icon,note}:
        一覧,▦,開始
        詳細,▤,タップ
        入力,✎,ボタン
        完了,✓,送信
    - kind: progress
      text: 接続済み
      value: 75
    - kind: card
      title: 未接続
      text: 完了画面からの戻り先
      tone: warning
    - kind: buttons
      items[2]{label,tone,mark}:
        プレビュー,accent,cursor
        共有,neutral,
    - kind: nav
      items[3]{label,icon}:
        画面,▭
        遷移,→
        設定,⚙
~~~

More design-work screens — wireframe, user flow, persona, journey,
usability test, A/B test, heatmap, design review, handoff, annotation,
states and form validation:

~~~toon
ui-mock:
  title: ワイヤーフレーム
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: ワイヤー
      actions[1]: ⋯
    - kind: canvas
      lines[5]: "┌──────────┐","│  Header  │","├──────────┤","│ □□□ □□□ │","│ ──────── │"
      text: 低忠実度
      tone: neutral
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 低,中,高
    - kind: rows
      items[3]{text,icon,note}:
        見出し,Ａ,必須
        画像,▭,任意
        ボタン,▬,主導線
    - kind: toggle
      text: 注釈を表示
      "on": true
    - kind: buttons
      items[2]{label,tone,mark}:
        共有,accent,cursor
        複製,neutral,
    - kind: nav
      items[3]{label,icon}:
        画面,▭
        部品,▦
        注釈,✎
~~~

~~~toon
ui-mock:
  title: ユーザーフロー
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 購入フロー
      actions[1]: ⋯
    - kind: stepper
      selected: 3
      items[5]: 商品,カート,入力,確認,完了
    - kind: canvas
      lines[3]: "商品 ─▶ カート","          │","完了 ◀─ 確認"
      text: 離脱率 18%
      tone: warning
    - kind: rows
      items[3]{text,icon,note}:
        入力で離脱,⚠,12%
        確認で離脱,⚠,4%
        完了,✓,82%
    - kind: card
      title: 改善案
      text: 入力項目を7から4へ減らす
      tone: info
    - kind: progress
      text: 完了率
      value: 82
    - kind: buttons
      items[1]{label,tone,mark}:
        案を試す,accent,cursor
~~~

~~~toon
ui-mock:
  title: ペルソナ
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: ペルソナ
      actions[1]: ⋯
    - kind: image
      art: ◯
      text: 田中さん・34歳
    - kind: rows
      items[4]{text,icon,note}:
        職業,▤,会社員
        利用場面,🚃,通勤中
        目的,◎,短時間で予約
        苦手,⚠,長い入力
    - kind: card
      title: 一言
      text: 乗り換えの合間に終わらせたい
      tone: info
    - kind: stats
      items[3]{label,value}:
        利用,週3回
        滞在,2分
        満足,"4.2"
    - kind: buttons
      items[2]{label,tone,mark}:
        編集,accent,cursor
        複製,neutral,
    - kind: nav
      items[3]{label,icon}:
        人物,◯
        行動,→
        画面,▭
~~~

~~~toon
ui-mock:
  title: ジャーニーマップ
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 体験の流れ
      actions[1]: ⋯
    - kind: stepper
      selected: 2
      items[4]: 発見,検討,購入,利用
    - kind: canvas
      lines[3]: "満足  ╱╲","     ╱  ╲__╱","不満 ╱"
      text: 感情曲線
      tone: accent
    - kind: rows
      items[4]{text,icon,note}:
        発見,🔍,広告
        検討,▤,比較
        購入,🛒,入力が長い
        利用,✓,簡単
    - kind: card
      title: 最大の不満
      text: 購入時の入力
      tone: danger
    - kind: progress
      text: 改善進捗
      value: 40
    - kind: buttons
      items[1]{label,tone,mark}:
        課題を見る,accent,cursor
~~~

~~~toon
ui-mock:
  title: ユーザビリティテスト
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: テスト結果
      actions[1]: ⋯
    - kind: stats
      items[4]{label,value}:
        参加者,"8人"
        成功率,75%
        平均時間,42秒
        満足,"4.1"
    - kind: checklist
      items[4]{text,checked}:
        予約できる,true
        変更できる,true
        取消できる,false
        問い合わせできる,true
    - kind: card
      title: つまずき
      text: 取消ボタンが見つからない
      tone: warning
    - kind: rows
      items[2]{text,icon,note}:
        録画,▶,"8件"
        メモ,✎,"23件"
    - kind: progress
      text: 修正済み
      value: 50
    - kind: buttons
      items[2]{label,tone,mark}:
        課題化,accent,cursor
        再テスト,neutral,
    - kind: nav
      items[3]{label,icon}:
        結果,✓
        録画,▶
        課題,⚠
~~~

~~~toon
ui-mock:
  title: ABテスト
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: A/Bテスト
      actions[1]: ⋯
    - kind: tabs
      look: segments
      selected: 2
      items[2]: A案,B案
    - kind: stats
      items[4]{label,value}:
        A転換,3.2%
        B転換,3.9%
        差,+0.7pt
        信頼,96%
    - kind: canvas
      lines[3]: "A ▓▓▓▓","B ▓▓▓▓▓▓","  └──────"
      text: B案が優勢
      tone: success
    - kind: progress
      text: 必要標本
      value: 88
    - kind: card
      title: 判定
      text: あと2日で確定できます
      tone: info
    - kind: buttons
      items[2]{label,tone,mark}:
        継続,accent,cursor
        終了,neutral,
~~~

~~~toon
ui-mock:
  title: ヒートマップ
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: タップ分布
      actions[1]: ⋯
    - kind: canvas
      lines[4]: "┌──────────┐","│  ░░  ▓▓  │","│ ░▓▓▓ ░░  │","│    ▓▓    │"
      text: 濃いほど多い
      tone: warning
    - kind: rows
      items[3]{text,icon,note}:
        購入ボタン,●,42%
        商品画像,▭,31%
        検索,🔍,12%
    - kind: tabs
      look: segments
      selected: 1
      items[3]: タップ,スクロール,視線
    - kind: slider
      text: 期間 7日
      value: 35
    - kind: card
      title: 気づき
      text: 下部の導線はほぼ押されていません
      tone: warning
    - kind: buttons
      items[1]{label,tone,mark}:
        改善案を作る,accent,cursor
~~~

~~~toon
ui-mock:
  title: デザインレビュー
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: レビュー
      actions[2]: 🔔,⋯
    - kind: bubble
      side: left
      text: ボタンの余白を広げたいです
      reaction: 👍
    - kind: bubble
      side: right
      text: 16pxから20pxへ変更しました
    - kind: checklist
      items[4]{text,checked}:
        余白,true
        色,true
        文字,false
        動き,false
    - kind: rows
      items[2]{text,icon,note}:
        未解決,💬,"3件"
        解決済み,✓,"12件"
    - kind: input
      leading: 💬
      text: コメントを追加
      trailing: ➤
    - kind: buttons
      items[2]{label,tone,mark}:
        承認,accent,cursor
        変更依頼,neutral,
    - kind: nav
      items[3]{label,icon}:
        画面,▭
        意見,💬
        履歴,◷
~~~

~~~toon
ui-mock:
  title: 開発ハンドオフ
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ハンドオフ
      actions[1]: ⋯
    - kind: stats
      items[4]{label,value}:
        画面,"24"
        部品,"48"
        トークン,"126"
        素材,"36"
    - kind: rows
      items[4]{text,icon,note}:
        色トークン,🎨,JSON
        アイコン,▦,SVG
        画像,▭,WebP
        仕様,▤,Markdown
    - kind: checklist
      items[4]{text,checked}:
        状態違い,true
        空状態,true
        エラー,true
        読み込み,false
    - kind: progress
      text: 準備率
      value: 92
    - kind: card
      title: 未準備
      text: 読み込み中の見た目
      tone: warning
    - kind: buttons
      items[2]{label,tone,mark}:
        書き出し,accent,cursor
        共有,neutral,
    - kind: nav
      items[3]{label,icon}:
        画面,▭
        部品,▦
        素材,▤
~~~

~~~toon
ui-mock:
  title: 仕様注釈
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 注釈
      actions[1]: ⋯
    - kind: canvas
      lines[4]: "┌──────────┐","│① Header  │","│② [購入]  │","└──────────┘"
      text: 番号で対応
      tone: info
    - kind: rows
      items[3]{text,icon,note}:
        ① 固定表示,📌,上部
        ② 主ボタン,▬,全幅
        ③ 余白,↔,20px
    - kind: toggle
      text: 寸法を表示
      "on": true
    - kind: tabs
      look: segments
      selected: 1
      items[3]: 寸法,色,文字
    - kind: card
      title: 補足
      text: 長い名前では2行まで許容
      tone: neutral
    - kind: buttons
      items[1]{label,tone,mark}:
        PDF化,accent,cursor
~~~

~~~toon
ui-mock:
  title: 状態一覧
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 状態
      actions[1]: ⋯
    - kind: card
      title: 空
      text: まだ何もありません
      action: 追加する
      tone: neutral
    - kind: card
      title: 読み込み中
      text: しばらくお待ちください
      tone: info
    - kind: card
      title: エラー
      text: 通信に失敗しました
      action: 再試行
      tone: danger
    - kind: card
      title: 完了
      text: 保存しました
      tone: success
    - kind: toast
      icon: ✓
      text: 完了通知の例
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        全状態を書き出し,accent,cursor
        閉じる,neutral,
    - kind: nav
      items[3]{label,icon}:
        状態,◐
        部品,▦
        仕様,▤
~~~

~~~toon
ui-mock:
  title: フォーム検証
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 入力フォーム
      actions[1]: ⋯
    - kind: input
      leading: ✉
      text: mail@example.jp
      trailing: ✓
    - kind: input
      leading: 🔒
      text: パスワード
      trailing: 👁
    - kind: toast
      icon: ⚠
      text: 8文字以上で入力してください
      tone: danger
    - kind: checklist
      items[3]{text,checked}:
        8文字以上,false
        数字を含む,true
        記号を含む,true
    - kind: progress
      text: 入力の進み具合
      value: 66
    - kind: toggle
      text: 利用規約に同意
      "on": false
    - kind: buttons
      items[2]{label,tone,mark}:
        登録,accent,cursor
        戻る,neutral,
    - kind: text
      text: エラーは項目の直下に出します
      look: muted
~~~

Workshop screens from the Portfolio tools, drawn the same way — a music studio
with tracks rather than a player, a table builder, a unit-aware calculator and
a PDF form studio:

~~~toon
ui-mock:
  title: 音楽工房
  chrome: browser
  theme: dark
  window_title: tools/#music-studio
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 🎵 音楽工房
      actions[2]: ▶,⋯
    - kind: canvas
      lines[4]: "旋律  ♪ ─ ♩ ─ ♪ ─ ─ ♬","低音  𝄢 ─ ─ ♩ ─ ─ ─ ♩","拍    1   2   3   4","      ├───────┤ ループ"
      text: 小節を並べて鳴らす
      tone: info
    - kind: tabs
      look: segments
      selected: 2
      items[3]: ピアノ,シンセ,太鼓
    - kind: slider
      text: テンポ
      value: 72
    - kind: toggle
      text: ループ再生
      "on": true
    - kind: buttons
      items[3]{label,tone,mark}:
        止める,neutral,
        鳴らす,accent,cursor
        書き出し,neutral,
    - kind: text
      text: 音はブラウザの中で作ります
      look: muted
~~~

~~~toon
ui-mock:
  title: 表作成工房
  chrome: browser
  theme: light
  window_title: tools/#table-studio
  parts[7]:
    - kind: appbar
      leading: ☰
      title: ▦ 表作成工房
      actions[2]: ⧉,⋯
    - kind: canvas
      lines[5]: "┌──────┬──────┬──────┐","│ 品名 │ 数量 │ 金額 │","├──────┼──────┼──────┤","│ りんご│   3  │  450 │","└──────┴──────┴──────┘"
      text: セルを選んで打つ
      tone: success
    - kind: rows
      items[3]{text,icon,note}:
        行を足す,＋,下へ
        列を足す,＋,右へ
        合計行,Σ,自動
    - kind: select
      text: 書き出し
      items[2]: Markdown,CSV
    - kind: toggle
      text: 見出し行を固定
      "on": true
    - kind: buttons
      items[2]{label,tone,mark}:
        取り消す,neutral,
        コピー,accent,cursor
    - kind: text
      text: 表は原稿にそのまま貼れます
      look: muted
~~~

~~~toon
ui-mock:
  title: 単位付き算出工房
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 🧮 単位付き算出
      actions[1]: ⋯
    - kind: field
      label: 速さ
      text: "36 km/h"
      note: 単位ごと書けます
    - kind: field
      label: 時間
      text: "25 min"
    - kind: divider
      text: 答え
    - kind: stats
      items[2]{label,value}:
        距離,15 km
        換算,10 m/s
    - kind: chip
      text: 単位の取り違えは警告
    - kind: buttons
      items[2]{label,tone,mark}:
        消す,neutral,
        計算,accent,cursor
    - kind: text
      text: 式は原稿の部品 calculation に置けます
      look: muted
~~~

~~~toon
ui-mock:
  title: PDF工房
  chrome: browser
  theme: light
  window_title: tools/#pdf-studio
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 📄 PDF工房
      actions[2]: 🖨,⋯
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        免許状申請,東京都,▤,info
        許可申請,東京都,▤,success
        届出書,東京都,▤,warning
        白紙,自由配置,▭,neutral
    - kind: toast
      icon: ℹ
      text: 様式は東京都教育委員会の原本です
      tone: info
    - kind: checklist
      items[3]{text,checked}:
        氏名を入れた,true
        住所を入れた,true
        押印欄を確認,false
    - kind: progress
      text: 記入の進み具合
      value: 66
    - kind: buttons
      items[2]{label,tone,mark}:
        下書き保存,neutral,
        印刷,accent,cursor
    - kind: text
      text: 他の道府県の様式は別に登録します
      look: muted
~~~

Screens from everyday references, generalized rather than reproduced — a
circular step sequencer, a parallel-and-skip diagram, a bot list, an avatar
picker, a sine-and-cosine correspondence and kaomoji characters:

~~~toon
ui-mock:
  title: 円形ステップシーケンサー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 🎛 ステップシーケンサー
      actions[1]: ⋯
    - kind: tabs
      selected: 3
      items[5]: キック,スネア,ハット,ゴースト,重ね
    - kind: canvas
      lines[5]: "        ● 1.0","   ●           ●"," ●       ╱       ●","   ●    ╱    ◉ 2.3","        ● 3.0"
      text: 円周が1小節、針が現在位置
      tone: info
    - kind: stats
      items[2]{label,value}:
        テンポ,174 BPM
        位置,"2.3"
    - kind: canvas
      lines[4]: "KICK  ■□□□□□□□□□■□□□□□","SNARE □□□□■□□□□□□□■□□□","HAT   ■□■□■□■□■□■□■□■□","GHOST □□□□□□■□□□□□□□■□"
      text: 下の格子でも同じ位置を打つ
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        止める,neutral,
        鳴らす,accent,cursor
    - kind: text
      text: 拍の頭は強く、裏は弱く鳴らします
      look: muted
~~~

~~~toon
ui-mock:
  title: 並列化と計算省略の模式図
  chrome: browser
  theme: light
  window_title: docs/parallel-and-skip
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 両方を組み合わせる
      actions[1]: ⋯
    - kind: canvas
      lines[4]: "直列  ■■■■■■■■■■■■","並列  ■■■■ ■■■■ ■■■■","省略  ■□■□■□□■□■□■","併用  ■■ ■■ ■■"
      text: 模式図であり、実測性能ではありません
      tone: info
    - kind: rows
      items[3]{text,icon,note}:
        並列化,▦,処理時間を短縮
        計算省略,✂,処理総量を削減
        併用,✓,必要な処理だけ並列
    - kind: card
      title: 先に取り除く
      text: 不要な処理を除いてから、残りを並列化します
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        戻る,neutral,
        適用対象を見る,accent,cursor
    - kind: text
      text: 灰色の升は、やらない処理です
      look: muted
~~~

~~~toon
ui-mock:
  title: ボット一覧
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ◯
      title: ボット
      actions[1]: ＋
    - kind: input
      leading: 🔍
      text: 検索
    - kind: divider
      text: プロジェクト向け
    - kind: rows
      items[2]{text,icon,note}:
        調査ボット Season2,🔵,11月23日
        調査ボット origin,🔵,11月23日
    - kind: divider
      text: その他
    - kind: rows
      items[2]{text,icon,note}:
        記録ボット,🟣,11月23日
        ヘルプボット,🟢,夕方
    - kind: nav
      items[3]{label,icon}:
        一覧,💬
        検索,🔍
        設定,⚙
~~~

~~~toon
ui-mock:
  title: アバター選択
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ✕
      title: アバターを選ぶ
      actions[1]: ✓
    - kind: image
      art: ◉‿◉
      text: 大きいプレビュー
    - kind: field
      label: 名前
      text: 調査ボット
    - kind: gallery
      columns: 3
      items[6]{title,note,art,tone}:
        雲,選択中,☁,info
        雫,,💧,neutral
        炎,,🔥,warning
        梟,,🦉,success
        芽,,🌱,success
        画面,,🖥,neutral
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        決める,accent,cursor
    - kind: text
      text: 選択中は注記でも示し、色だけに頼りません
      look: muted
~~~

~~~toon
ui-mock:
  title: サインとコサインの対応図
  chrome: browser
  theme: dark
  window_title: math/sine-cosine
  parts[6]:
    - kind: appbar
      leading: ‹
      title: サイン・コサイン
      actions[1]: ⋯
    - kind: canvas
      lines[5]: "     ╭───╮     サイン＝高さ","    │  ●─┼─    ╱╲    ╱╲","     ╰───╯    ╱  ╲  ╱  ╲","   円の点     コサイン＝横","              ╲    ╱╲    ╱"
      text: 円の上の点の高さと横位置が波になります
      tone: info
    - kind: stats
      items[3]{label,value}:
        サイン,高さ
        コサイン,横
        半径,"1"
    - kind: slider
      text: 角度
      value: 30
    - kind: chip
      text: 半径を1としたとき
    - kind: text
      text: 点が回ると、二つの波が同時に進みます
      look: muted
~~~

~~~toon
ui-mock:
  title: 顔文字キャラクター
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ‹
      title: 顔文字キャラクター
      actions[1]: ⋯
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        眠い,"(ー。ー)zz",😴,info
        嬉しい,"(♡ω♡)",💗,accent
        泣く,"(TДT)",🔔,warning
        ロボット,星つき,🤖,neutral
    - kind: chip
      text: "(ー。ー)zz"
    - kind: chip
      text: "(♡ω♡)"
    - kind: chip
      text: "(TДT)🔔"
    - kind: text
      text: 絵と顔文字を並べると、文字だけでも運べます
      look: muted
~~~

Flashcards for review, as a study screen and as a card inside a chat:

~~~toon
ui-mock:
  title: フラッシュカード学習
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ‹
      title: 看護ランダム復習 10枚
      actions[1]: ⇪
    - kind: stats
      items[3]{label,value}:
        不正解,"0"
        正解,"0"
        進捗,"1/10"
    - kind: card
      title: 質問
      text: 成人の安静時呼吸数の一般的な目安は？
      tone: info
    - kind: text
      text: タップして反転
      look: muted
    - kind: progress
      text: 10枚中1枚目
      value: 10
    - kind: buttons
      items[2]{label,tone,mark}:
        × わからない,danger,
        ✓ わかる,success,cursor
~~~

~~~toon
ui-mock:
  title: チャット内フラッシュカード
  chrome: phone
  theme: dark
  parts[5]:
    - kind: card
      title: フラッシュカード
      text: 低血糖でよくみられる症状を3つ挙げてください。
      tone: info
    - kind: buttons
      items[1]{label,tone,mark}:
        再開,accent,cursor
    - kind: text
      text: 💡 目標は10問中8問以上の正解！
      look: heading
    - kind: text
      text: 間違えた問題は繰り返し復習しましょう
      look: muted
    - kind: input
      leading: ＋
      text: 次の10問
      trailing: 🎙
~~~

Overlapping cards in an app switcher, a share sheet, and an approval card:

~~~toon
ui-mock:
  title: アプリ切り替え
  chrome: phone
  theme: dark
  parts[6]:
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        チャット,左のカード,💬,neutral
        メール,中央のカード,✉,info
        学習,右のカード,🃏,neutral
    - kind: appbar
      leading: ‹
      title: メール
      actions[3]: ☆,🗄,🗑
    - kind: text
      text: データへのアクセスが許可されました
      look: heading
    - kind: text
      text: 許可していない場合は、アプリを削除してください
      look: muted
    - kind: buttons
      items[1]{label,tone,mark}:
        アプリを管理する,accent,cursor
    - kind: buttons
      items[2]{label,tone,mark}:
        ↩ 返信,info,
        ↪ 転送,info,
~~~

~~~toon
ui-mock:
  title: シェア先シート
  chrome: phone
  theme: dark
  parts[4]:
    - kind: appbar
      title: シェア先
      actions[1]: ×
    - kind: image
      art: 📱
    - kind: text
      text: 画面プレビューを共有します
      look: muted
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        シェア,,⇪,info
        メッセージ,,💬,neutral
        ストーリーズ,,⊕,accent
        ダイレクト,,➤,neutral
~~~

~~~toon
ui-mock:
  title: 承認カード
  chrome: phone
  theme: dark
  parts[5]:
    - kind: appbar
      leading: ☰
      avatar: ◯
      title: 承認が必要です
      actions[1]: ⋯
    - kind: text
      text: プルリクエストを更新し、追加した例の内容と例数を反映させたい
    - kind: rows
      items[4]{text,icon,note}:
        操作,,プルリクエストの更新
        アカウント,,所有者
        リポジトリ,,図の描画
        番号,,"315"
    - kind: buttons
      items[1]{label,tone,mark}:
        許可する,accent,cursor
    - kind: buttons
      items[1]{label,tone,mark}:
        許可しない,neutral,
~~~

An activity home with a streak card and video cards, a music player, a mail
receipt, a vertical video, a task list and its detail, a plugin list, and a
settings screen:

~~~toon
ui-mock:
  title: アクティビティと連続記録
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ☰
      title: アクティビティ
    - kind: card
      title: 🔥 開始する
      text: 今日から開始して連続記録を作りましょう
      note: 月 火 水 木 金 土 日
      tone: danger
    - kind: tabs
      look: segments
      items[3]: 家計,科学と技術,学習
      selected: 1
    - kind: gallery
      columns: 2
      items[2]{title,note,art,tone}:
        家計を整える,▶ 0:52 ・ 投稿者,📊,info
        修理かリースか,▶ 3:12 ・ 投稿者,🚗,neutral
    - kind: text
      text: ノートブック
      look: heading
    - kind: input
      leading: ＋
      text: メッセージ
      trailing: 🎙
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        ショッピング,🛍
        検索,🔍
        詳細情報,🎓
      selected: 4
~~~

~~~toon
ui-mock:
  title: 音楽プレイヤーの再生画面
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ⌄
      title: 再生中
      actions[2]: 📺,⋯
    - kind: image
      art: 🎸
      text: ジャケット画像
    - kind: text
      text: 曲名 ›
      look: heading
    - kind: text
      text: アーティスト名
      look: muted
    - kind: chip
      text: 👍 3.4万
    - kind: progress
      text: 2:03 / 3:52
      value: 53
    - kind: buttons
      items[3]{label,tone,mark}:
        ⏮ 前へ,neutral,
        ▶ 再生,accent,cursor
        ⏭ 次へ,neutral,
~~~

~~~toon
ui-mock:
  title: メールの領収書
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: メール
      actions[3]: ☆,🗄,🗑
    - kind: text
      text: ストアからの領収書です
      look: heading
    - kind: chip
      text: 受信トレイ
    - kind: card
      title: 購入したアプリ
      text: 購入先: ストア ・ アイテム: 購入したアプリ
      tone: info
    - kind: rows
      items[1]{text,icon,note}:
        ストア,✉,12月25日
    - kind: text
      text: 領収書の本文がここに入ります
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        ≪ 全員に返信,info,
        ↪ 転送,info,
~~~

~~~toon
ui-mock:
  title: 縦動画
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: ショート動画
      actions[3]: 🔊,🔍,⋯
    - kind: text
      text: 古い建物で見かけるレトロなフォントの正体！
      look: heading
    - kind: image
      art: 🔤
      text: エスカレータ非常停止ボタンの案内板
    - kind: rows
      items[4]{text,icon,note}:
        いいね,♡,1.6K
        保存,🔖,"270"
        コメント,💬,"86"
        シェア,➤,
    - kind: text
      text: 投稿者 ・ 古い建物で見かけるレトロなフォントの正体！
      look: muted
    - kind: progress
      value: 5
    - kind: nav
      items[4]{label,icon}:
        ホーム,⌂
        ショート,▶
        作成,＋
        マイページ,◯
      selected: 2
~~~

~~~toon
ui-mock:
  title: タスク一覧
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ☰
      title: タスク
      actions[1]: M
    - kind: select
      items[1]: すべてのチャンネル
    - kind: divider
      text: 重要 ・ 37
    - kind: rows
      items[5]{text,icon,note}:
        開いているPRとイシューを片付ける,◌,対応中 ・ 3分前
        TOONの定義1つから実装とグラフ,◌,対応中 ・ 5分前
        シミュレーション工房を書き直す,◯,レビュー待ち ・ 1時間前
        単位付き計算工房を検算する,◯,レビュー待ち ・ 2時間前
        工房の残りの式を検算する,◯,レビュー待ち ・ 3時間前
    - kind: input
      text: タスクを追加…
      trailing: 🎙
    - kind: nav
      items[4]{label,icon}:
        チャット,💬
        タスク,☑
        カード,▦
        端末,💻
      selected: 2
~~~

~~~toon
ui-mock:
  title: タスク詳細
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 重要
      actions[1]: ⋯
    - kind: progress
      text: 進み具合
      value: 20
    - kind: text
      text: 開いているPRとイシューを片付ける
      look: heading
    - kind: text
      text: 開いているPRとイシューを減らす作業で、見回りは続きます
      look: muted
    - kind: chip
      text: 対応中 ・ 3分前に更新
    - kind: rows
      items[3]{text,icon,note}:
        前の7ステップ,›,
        クラウドブラウザを使用しました,🌐,
        完了したステップ,✓,
    - kind: input
      leading: ＋
      text: タスクに返信
      trailing: 🎙
~~~

~~~toon
ui-mock:
  title: プラグイン一覧
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ×
      title: プラグイン
      actions[1]: "8"
    - kind: chip
      text: 8件接続済み
    - kind: tabs
      look: segments
      items[3]: デザイン,音楽,仕事管理
    - kind: tabs
      items[3]: すべて,接続済み,ファイルとドキュメント
      selected: 1
    - kind: rows
      items[4]{text,icon,note}:
        メール,✉,接続
        小規模事業,☑,追加
        チャット,💬,接続
        マーケティング,📣,追加
    - kind: text
      text: まずはここから ›
      look: muted
    - kind: input
      leading: 🔍
      text: プラグインを検索
~~~

~~~toon
ui-mock:
  title: アカウントと使用量の設定
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      title: 設定
      actions[1]: 完了
    - kind: input
      leading: 🔍
      text: 設定を検索
    - kind: divider
      text: アカウント
    - kind: rows
      items[2]{text,icon,note}:
        アカウント,M,✓
        アカウントを追加,＋,
    - kind: chip
      text: 🎟 招待をプレゼント ・ 残り4件
    - kind: divider
      text: 使用量
    - kind: rows
      items[3]{text,icon,note}:
        使用量,◷,›
        モデル,⚙,標準 ›
        プラグイン,▦,9件接続済み ›
    - kind: card
      title: サブスクリプションを管理
      text: プランの変更またはキャンセルはWebで行ってください
      tone: neutral
~~~

The patterns the earlier screens had not used yet — a breadcrumb, an accordion
and pagination on a help page, an open menu and radio buttons on a dark
settings screen, and a table of figures — then a game handheld, a sticky note
and a dark reading screen:

~~~toon
ui-mock:
  title: ヘルプの記事ページ
  chrome: browser
  theme: light
  window_title: example.jp/help
  parts[5]:
    - kind: breadcrumb
      items[3]: ホーム,ヘルプ,使い方
    - kind: text
      text: 使い方
      look: heading
    - kind: accordion
      items[3]{text,open}:
        はじめに,true
        よくある質問,
        困ったときは,
    - kind: lines
      count: 2
    - kind: pagination
      count: 5
      selected: 2
~~~

~~~toon
ui-mock:
  title: 表示設定（ダーク）
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 表示設定
    - kind: text
      text: 並び順
      look: muted
    - kind: menu
      items[3]: 新しい順,古い順,名前順
      selected: 1
    - kind: divider
      text: テーマ
    - kind: radio
      items[3]: ライト,ダーク,自動
      selected: 2
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        保存,accent,cursor
    - kind: nav
      selected: 4
      items[4]{label,icon}:
        ホーム,⌂
        検索,🔍
        通知,🔔
        設定,⚙
~~~

~~~toon
ui-mock:
  title: 記事の閲覧数（ダーク）
  chrome: browser
  theme: dark
  window_title: example.jp/stats
  parts[4]:
    - kind: text
      text: 記事の閲覧数
      look: heading
    - kind: table
      rows[4]:
        - [3]: 記事,閲覧,共有
        - [3]: 枠と影,"310","12"
        - [3]: 色の話,"205","8"
        - [3]: 文字の置き方,"158","5"
    - kind: pagination
      count: 9
      selected: 3
    - kind: toast
      icon: ✓
      tone: success
      text: 集計を更新しました
~~~

~~~toon
ui-mock:
  title: 携帯ゲーム機の冒険画面
  chrome: handheld
  theme: dark
  parts[5]:
    - kind: text
      text: ほしのぼうけん
      look: heading
    - kind: canvas
      lines[4]: ╭─────╮,│ ★   │,│  ▲  │,╰─────╯
      text: ほしの丘
    - kind: stats
      items[2]{label,value}:
        HP,"42"
        コイン,"128"
    - kind: progress
      text: 次のレベルまで
      value: 65
    - kind: buttons
      items[2]{label,tone,mark}:
        つづける,accent,cursor
        やめる,neutral,
~~~

~~~toon
ui-mock:
  title: 買い物メモの付箋
  chrome: note
  parts[3]:
    - kind: text
      text: 買い物メモ
      look: heading
    - kind: checklist
      items[3]{text,checked}:
        牛乳,true
        卵,
        パン,
    - kind: text
      text: 金曜までに
      look: muted
~~~

~~~toon
ui-mock:
  title: 夜の読書画面（ダーク）
  chrome: phone
  theme: dark
  parts[6]:
    - kind: statusbar
      time: "23:40"
      icons[2]: 🛜,🔋
    - kind: appbar
      leading: ‹
      title: よるのほん
      actions[1]: 🔖
    - kind: tabs
      look: segments
      items[2]: ライト,ダーク
      selected: 2
    - kind: text
      text: 星あかりの下で、ページをめくる音だけが聞こえた。
    - kind: slider
      text: 明るさ
      value: 30
    - kind: progress
      text: 読み進み
      value: 48
~~~

Every text is at most 120 characters and is HTML-escaped. More than 10 parts, 3
buttons, 6 menu items, 6 checklist items or 6 lines (and the limits in the tables above), an unknown `kind`, a `selected`
number outside the list, an unknown `chrome` and unknown fields raise `ValueError`.
An empty TOON cell means the field is not set, so a button row with an empty
`mark` cell is fine. Meaning never rests on colour alone: the pressed button has an
outline and ▶, the selected menu item has a bar and ✓, checked items have ☑, the
current tab, step, page and navigation item are bold with a bar or a thick border, a
switch says オン or オフ, and a wrong field is dashed with ⚠.
The note uses fixed dark text on yellow (`#3b3000` on `#fff3b0`, measured in the tests)
in both themes, and paper dark ink on cream; the window and the plain frame follow the page theme.

## Charts, formulas, code and flows

The parts above draw screens; these draw the figures a workshop page puts beside
them — a multi-curve chart with its numeric table, a check table with totals, a
formula with its curve, a normal/mutated pair, an empty box with the code that
catches it, a proposition flow, a dashboard, an ancestor line and a scatter
against the diagonal. Each is one `ui-mock` to copy; the numbers are the ones
shown, the drawing is not a measurement.

~~~toon
ui-mock:
  title: Airy透過率とフィネスの表
  chrome: window
  window_title: Airy transmittance
  parts[2]:
    - kind: chart
      text: 透過率（半値線とカーソル -0.2）
      x_label: FSR比
      y_label: 透過率
      threshold:
        value: 0.5
        label: 半値
      cursor:
        value: -0.2
        label: "-0.2"
      series[3]:
        - label: R=0.1
          note: "0.46"
          points[10]: -0.5,0.35,-0.25,0.55,0,0.85,0.25,0.55,0.5,0.35
        - label: R=0.2
          note: "0.28"
          points[10]: -0.5,0.18,-0.25,0.42,0,0.92,0.25,0.42,0.5,0.18
        - label: R=0.9
          note: "0.05"
          points[14]: -0.5,0.02,-0.2,0.05,-0.05,0.35,0,1,0.05,0.35,0.2,0.05,0.5,0.02
    - kind: table
      rows[4]:
        - [4]: R,フィネス厳密,フィネス近似,誤差%
        - [4]: "0.1","1.10","1.05","-4.5"
        - [4]: "0.2","1.76","1.57","-10.8"
        - [4]: "0.9","29.8","31.4","+5.4"
~~~

~~~toon
ui-mock:
  title: 異常と正常の機械的比較
  chrome: plain
  parts[1]:
    - kind: table
      rows[5]:
        - [4]: 対象,English,Japanese,空欄
        - [4]: P9,✓→✓,✓→✓,×→✓
        - [4]: Qxx,×→✓,✓→✓,×→✓
        - [4]: P1x,✓→✓,×→✓,✓→✓
        - [4]: 空欄,×→✓,×→✓,✓→✓
      foot[4]: 合計,6/12→12/12,27/27,—
      tones[2]{cell,tone}:
        r2c4,success
        r3c2,success
~~~

~~~toon
ui-mock:
  title: クーロンとレナード・ジョーンズのポテンシャル
  chrome: window
  window_title: U(r)
  parts[2]:
    - kind: formula
      text: U(r) = Kq1q2/r + 4ε[(σ/r)^12 − (σ/r)^6]
      items[3]{label,value}:
        K,クーロン定数
        ε,井戸の深さ
        σ,ゼロ交差の距離
    - kind: chart
      x_label: r (nm)
      y_label: U (kJ/mol)
      series[1]:
        - label: U(r)
          points[14]: 0.25,8,0.3,1.5,0.35,-0.8,0.4,-1,0.5,-0.6,0.7,-0.2,1,0
      marks[4]{x,y,text}:
        0.3,1.5,"0.30"
        0.35,-0.8,"0.35"
        0.4,-1,"0.40"
        1,0,"1.00"
~~~

~~~toon
ui-mock:
  title: 縦方向クリッピングの正常と変異
  chrome: plain
  parts[1]:
    - kind: columns
      items[2]:
        - title: 正常
          parts[1]:
            - kind: chart
              x_label: 段
              y_label: 値
              band:
                from: 2.5
                to: 3
                label: clipping失敗
                tone: danger
              series[1]:
                - label: 正常
                  tone: success
                  points[8]: 0,0,1,1,2,2,3,3
        - title: 変異
          parts[1]:
            - kind: chart
              x_label: 段
              y_label: 値
              band:
                from: 2.5
                to: 3
                label: clipping失敗
                tone: danger
              series[1]:
                - label: 変異
                  tone: danger
                  points[8]: 0,0,1,1.6,2,2.4,3,2.6
~~~

~~~toon
ui-mock:
  title: 空のスクロールポートと判定コード
  chrome: window
  window_title: empty_scrollport
  parts[2]:
    - kind: box
      items[2]{label,width,height,note,tone}:
        正常,160,80,内側も見える,success
        変異,160,0,外側だけ,danger
    - kind: code
      text: JavaScript
      tone: danger
      lines[2]: "if (width <= 0 || height <= 0)","  failed.push('empty_scrollport');"
~~~

~~~toon
ui-mock:
  title: 宣言経路から命題生成まで
  chrome: plain
  parts[2]:
    - kind: flow
      items[3]{text,note,tone,mark}:
        宣言経路,home→lantern→home,info,
        証拠,BrowserTestKitの操作と観測,accent,
        命題,PythDRagorasが生成,success,✓
    - kind: cells
      header: true
      rows[3]:
        - [2]: 命題,観点
        - [2]: 到達性,往復
        - [2]: 識別子の一意性,観測の完全性
~~~

~~~toon
ui-mock:
  title: 汎用ダッシュボード
  chrome: window
  window_title: Dashboard
  parts[6]:
    - kind: appbar
      title: 観測ダッシュボード
      actions[1]: ⚙
    - kind: chip
      text: 稼働中
      tone: success
      on: true
    - kind: select
      text: 対象
      items[1]: すべて
    - kind: stats
      items[3]{label,value}:
        対象,"12"
        観測,"27"
        証拠,"9"
    - kind: table
      rows[3]:
        - [3]: 対象,観測,証拠
        - [3]: home,到達,ログ
        - [3]: lantern,往復,画面
    - kind: buttons
      items[2]{label,tone,mark}:
        更新,accent,cursor
        書き出し,neutral,
~~~

~~~toon
ui-mock:
  title: vendor祖先グラフと判定
  chrome: plain
  parts[2]:
    - kind: flow
      items[3]{text,note,tone,mark}:
        過去,旧pin,neutral,
        採用中,現在のpin,success,✓
        候補,新しいpin,info,
    - kind: checklist
      items[3]{text,checked}:
        回帰なし（×なら候補を捨てる）,true
        正当な更新（✓なら採用）,true
        分岐した履歴なし（×なら要調査）,true
~~~

~~~toon
ui-mock:
  title: ピタゴラス期待値と実測の散布
  chrome: window
  window_title: E = S^γ/(S^γ+L^γ)
  parts[3]:
    - kind: formula
      text: E = S^γ / (S^γ + L^γ)
      items[3]{label,value}:
        S,強さ
        L,負荷
        γ,指数
    - kind: chart
      look: scatter
      diagonal: true
      x_label: 期待値 %
      y_label: 実測 %
      series[1]:
        - label: 実測
          points[12]: 10,18,25,22,40,55,55,48,70,82,85,78
      marks[2]{x,y,text}:
        40,55,対角線の上
        55,48,対角線の下
    - kind: text
      text: 残差は対角線からの縦のずれ
      look: muted
~~~

## A GitHub overview space

A phone overview of many repositories: a failure banner and number tiles, tabs
for repositories, pull requests and CI runs, filter chips, a repository picker,
status rows, an expanded repository card and the space's own menu sheet. Counts
and names below are illustrative.

~~~toon
ui-mock:
  title: GitHub連携スペース・リポジトリ一覧
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      avatar: ◯
      title: GitHub連携
      actions[1]: …
    - kind: text
      text: github.com/example
      look: muted
    - kind: toast
      text: CI失敗 1 件（追跡中ワークフロー 32 件）
      tone: danger
      icon: ●
    - kind: stats
      items[3]{label,value}:
        リポジトリ,"49"
        オープン PR,"4"
        オープン Issue,"7"
    - kind: tabs
      selected: 1
      items[3]: リポジトリ 49,PR 4,CI 96
    - kind: input
      leading: 🔍
      text: 名前・説明で絞り込み
    - kind: rows
      items[4]{text,icon,note}:
        BlueProbe（Python ★1）,●,成功
        OneLaunchNumerousModules（Python ★1）,●,実行中
        nvd_nist_known_vulns（Python ★1）,,CI —
        ONTO（Python ★1）,●,成功
    - kind: text
      text: PR 数と Issue 数は分離して数える
      look: muted
~~~

~~~toon
ui-mock:
  title: GitHub連携スペース・PR一覧
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      avatar: ◯
      title: GitHub連携
      actions[1]: …
    - kind: text
      text: 追跡中ワークフロー 36 件の最新状態
      look: muted
    - kind: stats
      items[3]{label,value}:
        リポジトリ,"49"
        オープン PR,"3"
        オープン Issue,"7"
    - kind: tabs
      selected: 2
      items[3]: リポジトリ 49,PR 3,CI 96
    - kind: rows
      items[3]{text,icon,note}:
        Sync canonical workshop figures（MAKIMONO #496）,,更新 1分前
        Display saved round-face preferences（github.io #1133）,,更新 3分前
        Sync Markdown heading anchors（Aoi #737）,,更新 8分前
    - kind: text
      text: head と branch、コメント数を各行に添える
      look: muted
~~~

~~~toon
ui-mock:
  title: GitHub連携スペース・CI一覧
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      avatar: ◯
      title: GitHub連携
      actions[1]: …
    - kind: tabs
      selected: 3
      items[3]: リポジトリ 49,PR 3,CI 96
    - kind: chip
      text: すべて
      on: true
    - kind: chip
      text: 失敗
    - kind: chip
      text: 実行中
    - kind: chip
      text: 成功
    - kind: select
      items[1]: 全リポジトリ
~~~

The CI rows under those filters, and one repository opened up:

~~~toon
ui-mock:
  title: GitHub連携スペース・CI実行中
  chrome: phone
  theme: light
  parts[3]:
    - kind: rows
      items[4]{text,icon,note}:
        Shared tool lock（Aoi・schedule）,●,実行中
        CI（MAKIMONO・PR #496）,●,実行中
        LibreChat Docker smoke（MAKIMONO）,●,実行中
        Pages（MAKIMONO・PR #496）,●,実行中
    - kind: text
      text: sha・branch・開始時刻を各行に添える
      look: muted
    - kind: chip
      text: ● 実行中
      tone: info
~~~

~~~toon
ui-mock:
  title: GitHub連携スペース・リポジトリ詳細
  chrome: phone
  theme: light
  parts[6]:
    - kind: rows
      items[2]{text,icon,note}:
        markdown（Python ★1）,●,待機中
        MAKIMONO（Python ★1）,●,失敗
    - kind: text
      text: Cross-runtime capability integration. Summon the tools you need.
    - kind: pairs
      items[4]{label,value}:
        最終 push,12/31 14:40
        Fork 数,"0"
        オープン（PR+Issue 合算）,1 件
        最新 CI,CI・f1cbf1f
    - kind: buttons
      items[2]{label,tone,mark}:
        GitHub で開く,neutral,
        最新 run を開く,neutral,
    - kind: buttons
      items[1]{label,tone,mark}:
        CI監視に追加,accent,cursor
    - kind: rows
      items[2]{text,icon,note}:
        SakAnalytics（Python ★1）,,CI —
        myon-bioinformatics（Python ★2）,●,成功
~~~

~~~toon
ui-mock:
  title: GitHub連携スペース・メニューシート
  chrome: phone
  theme: light
  parts[4]:
    - kind: image
      art: 📖
    - kind: text
      text: GitHub連携スペース
      look: heading
    - kind: rows
      items[4]{text,icon,note}:
        共同投稿者を招待,👥,
        名前を変更,✎,
        アイコンを変更,▢,
        ライブラリに移動,⇥,
    - kind: chip
      text: 🗑 削除
      tone: danger
~~~

## Common menu roles in a studio

Three symbols keep three separate jobs in every studio, so a screen never
needs a legend of its own: ☰ (three lines) opens the global destinations,
＝ (two lines) opens this studio's own sidebar, and ⋮ (vertical dots) opens
the common operations. The history operations live in ⋮ — one or two steps
back, one or two steps forward, and holding the current state aside — and an
item that cannot run keeps its place and says 無効, whether the studio does
not support history or there is no history yet. The mocks below draw that
disabled state in the row's note, as the parts have no disabled state of
their own. Names and counts are illustrative.

~~~toon
ui-mock:
  title: 工房の共通クローム（☰・＝・⋮の役割）
  chrome: phone
  theme: light
  parts[4]:
    - kind: appbar
      leading: ☰
      title: ○○工房
      actions[2]: ＝,⋮
    - kind: rows
      items[3]{text,icon,note}:
        全体の行き先,☰,三本線
        この工房のサイドバー,＝,二本線
        共通操作（履歴など）,⋮,縦の三点
    - kind: image
      art: ▢
      text: 工房の作業面
    - kind: text
      text: 記号の役割は工房が替わっても同じ
      look: muted
~~~

The ⋮ menu open in the middle of a history: steps that exist can run, a step
that does not says 無効 in place.

~~~toon
ui-mock:
  title: 共通操作メニュー（履歴の途中）
  chrome: phone
  theme: light
  parts[4]:
    - kind: appbar
      leading: ☰
      title: ○○工房
      actions[2]: ＝,⋮
    - kind: text
      text: 共通操作
      look: heading
    - kind: rows
      items[5]{text,icon,note}:
        1つ戻す,↩,
        2つ戻す,↩,
        1つ進む,↪,
        2つ進む,↪,無効
        一時保持,▣,
    - kind: text
      text: 進めるのは1つ先まで
      look: muted
~~~

The same menu where history cannot run at all — the studio does not support
it, or nothing has happened yet. Every item stays, disabled, so the menu's
shape does not change between studios.

~~~toon
ui-mock:
  title: 共通操作メニュー（履歴なし・未対応）
  chrome: phone
  theme: light
  parts[4]:
    - kind: appbar
      leading: ☰
      title: ○○工房
      actions[2]: ＝,⋮
    - kind: text
      text: 共通操作
      look: heading
    - kind: rows
      items[5]{text,icon,note}:
        1つ戻す,↩,無効
        2つ戻す,↩,無効
        1つ進む,↪,無効
        2つ進む,↪,無効
        一時保持,▣,無効
    - kind: text
      text: 履歴に未対応、または履歴がまだ無い
      look: muted
~~~

And the other two symbols opened: ＝ shows only this studio's sidebar, ☰
shows the destinations of the whole site.

~~~toon
ui-mock:
  title: 工房のサイドバー（＝で開く）
  chrome: phone
  theme: light
  parts[5]:
    - kind: appbar
      leading: ☰
      title: ○○工房
      actions[2]: ＝,⋮
    - kind: text
      text: この工房のサイドバー
      look: heading
    - kind: rows
      items[4]{text,icon,note}:
        素材,▢,
        設定,⚙,
        書き出し,⇥,
        使い方,？,
    - kind: divider
    - kind: text
      text: ＝で閉じる・☰は全体の行き先のまま
      look: muted
~~~

~~~toon
ui-mock:
  title: 全体の行き先（☰で開く）
  chrome: phone
  theme: light
  parts[4]:
    - kind: appbar
      leading: ☰
      title: 全体の行き先
      actions[1]: ⋮
    - kind: rows
      items[4]{text,icon,note}:
        ホーム,⌂,
        工房一覧,▦,
        ライブラリ,▤,
        設定,⚙,
    - kind: divider
    - kind: text
      text: 工房ごとの項目は＝のサイドバーへ
      look: muted
~~~

## Keeping one object's contour and moving it (AR)

The first step toward an AR extension of a 3D studio is smaller than
reconstruction: pick one specific object, keep its contour, and move that
contour as one rigid piece over the camera background. The original outline
stays behind as a ghost, so what moved — and what did not change — can be
seen at once. The contour below is an invented pentagon; its numbers are
illustrative, worked out from the coordinates drawn, not measured from any
footage. Moving by a delta Δ = (+50, +10) is a translation only: every edge
keeps its length, so the perimeter and the area are unchanged and the
centroid shifts by exactly Δ. Rotation, scaling and reshaping are later
steps, not part of this move.

~~~toon
ui-mock:
  title: ARで輪郭を保持して移動（元の輪郭はゴースト）
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 3D工房 AR
      actions[2]: ＝,⋮
    - kind: chip
      text: 📷 カメラ背景 オン
      on: true
    - kind: chip
      text: 対象の輪郭 選択中
      on: true
    - kind: image
      lines[3]:
        - [12]: 0,0,30,0,40,20,25,35,5,30,0,0
        - [12]: 50,10,80,10,90,30,75,45,55,40,50,10
        - [4]: 19,16,69,26
      dots[2]:
        - [3]: 19,16,2
        - [3]: 69,26,2
      labels[3]{x,y,text}:
        20,42,元の輪郭
        70,52,移動後
        44,14,Δ
      text: 左が元の輪郭（ゴースト）・右が移動後・丸は重心
    - kind: slider
      text: 移動 Δx
      value: 50
    - kind: buttons
      items[2]{label,tone,mark}:
        元に戻す,neutral,
        ここに置く,accent,cursor
    - kind: text
      text: 形は変えず、輪郭ごと平行移動する
      look: muted
~~~

The same move checked as numbers: the invariant is stated, not assumed.
Edge lengths, perimeter and area match before and after; only the centroid
moved, by Δ. A studio that cannot show this table has not yet shown that
the contour was kept.

~~~toon
ui-mock:
  title: 輪郭移動の不変量チェック（辺・周長・面積・重心）
  chrome: window
  window_title: 輪郭の不変量
  theme: light
  parts[5]:
    - kind: formula
      text: "p' = p + Δ,  Δ = (+50, +10)"
      items[2]{label,value}:
        p,元の輪郭の頂点
        "p'",移動後の頂点
      note: 回転・拡大縮小・変形は含まない
    - kind: table
      rows[5]:
        - [3]: 量,移動前,移動後
        - [3]: 辺の長さ,"30・22.4・21.2・20.6・30.4","30・22.4・21.2・20.6・30.4"
        - [3]: 周長,"124.6","124.6"
        - [3]: 面積,"1037.5","1037.5"
        - [3]: 重心,"(18.9, 15.9)","(68.9, 25.9)"
    - kind: checklist
      items[3]{text,checked}:
        辺の長さ・周長・面積が同じ,true
        重心の移動が Δ と同じ,true
        元の輪郭がゴーストで残る,true
    - kind: chip
      text: ✓ 形は不変
      on: true
    - kind: text
      text: 数値は描いた五角形の座標から計算した見本
      look: muted
~~~

And the state before any of that can run: no camera permission yet, or no
contour selected. The operations keep their places and say 無効, as in the
common menu above, and the screen says what is missing instead of offering
a move that would silently do nothing. Camera frames stay on the device:
the background is a backdrop, not an upload.

~~~toon
ui-mock:
  title: AR輪郭移動の未使用状態（カメラ・輪郭なし）
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      title: 3D工房 AR
      actions[2]: ＝,⋮
    - kind: toggle
      text: カメラ背景
      on: false
    - kind: image
      art: ▢
      text: カメラ背景はまだ無い（映像は端末内のみ）
    - kind: rows
      items[3]{text,icon,note}:
        対象の輪郭を選ぶ,◎,未選択
        輪郭を移動する,⇥,無効
        ここに置く,▣,無効
    - kind: toast
      text: まずカメラを許可し、対象の輪郭を選ぶ
      icon: 📷
    - kind: text
      text: 選ぶまでは移動も配置もできない
      look: muted
~~~


Coarse hand work and precise text work share one state. Tossing the object
off-view stashes it — it is not deleted — and the text command 「戻ってきて」
(or the button) recalls the same object with the same shape. The shape lives
in object-local coordinates; position, rotation and scale are a separate
transform, so a stash, a recall and a save/reload all keep the contour.

~~~toon
ui-mock:
  title: ARワークスペースの退避と呼び戻し（stash／recall）
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: 3D工房 AR
      actions[2]: ＝,⋮
    - kind: chip
      text: 📦 退避中 1件（削除ではない）
      on: true
    - kind: image
      lines[3]:
        - [12]: 5,5,35,5,45,25,30,40,10,35,5,5
        - [4]: 45,25,85,25
        - [10]: 85,10,105,10,105,40,85,40,85,10
      labels[3]{x,y,text}:
        22,50,元の輪郭
        65,18,視界外へ放る
        95,50,退避トレイ
      text: 放ると視界外へ退避し、形はそのまま残る
    - kind: rows
      items[2]{text,icon,note}:
        五角形オブジェクト,◎,退避中・形状保持
        保存して再読込,▣,退避状態も保つ
    - kind: input
      leading: ＋
      text: 戻ってきて
      trailing: 🎙
    - kind: buttons
      items[2]{label,tone,mark}:
        戻ってきて,accent,cursor
        ここに置く,neutral,
    - kind: toast
      text: 同じオブジェクトが同じ形で戻る
      icon: ↩
    - kind: text
      text: つかむ・動かす・置く・離すは指やマウスで大づかみに
      look: muted
~~~

The rotary dial is the reusable sensory part for coarse rotation; the text
panel beside it writes the same transform precisely. Turning the dial
updates the angle in the panel, and typing an angle, a position or an equal
spacing turns the dial — one state, two hands.

~~~toon
ui-mock:
  title: 回転ダイヤルと精密テキスト指定（同じ状態）
  chrome: window
  window_title: 変換（位置・回転・拡縮）
  theme: light
  parts[7]:
    - kind: image
      lines[3]:
        - [20]: 50,5,72,12,88,28,92,50,84,72,66,88,44,92,24,82,10,62,8,38
        - [4]: 50,50,72,28
        - [4]: 50,50,50,10
      dots[1]:
        - [3]: 50,50,3
      labels[3]{x,y,text}:
        50,100,回転ダイヤル
        80,22,30°
        50,2,0°
      text: ダイヤルを回すと角度が変わる（再利用部品）
    - kind: slider
      text: 角度
      value: 30
    - kind: table
      rows[5]:
        - [3]: 量,現在値,指定方法
        - [3]: 位置,"x=120, y=40",テキスト
        - [3]: 角度,30°,ダイヤル／テキスト
        - [3]: 拡縮,"1.0",指／テキスト
        - [3]: 等間隔,"25",テキスト
    - kind: field
      label: 精密指定
      text: "x=120 y=40 角度=30° 等間隔=25"
      note: 感覚操作と同じ状態を読み書きする
    - kind: checklist
      items[3]{text,checked}:
        形状はオブジェクト局所座標で不変,true
        位置・回転・拡縮は変換として分離,true
        ダイヤルとテキストが相互に反映,true
    - kind: buttons
      items[2]{label,tone,mark}:
        元に戻す,neutral,
        適用,accent,cursor
    - kind: text
      text: 数値は見本。実測ではない
      look: muted
~~~

Voice is a later, explicit layer. First the recognised words become text
and wait for a send confirmation; only an explicitly switched-on voice mode
may send automatically after recognition, and unsupported operations are
never run directly by voice. The microphone starts only on an explicit tap
and nothing is recorded or sent off the device by the backdrop itself.

~~~toon
ui-mock:
  title: 音声「戻ってきて」の送信前確認（音声モードOFF）
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 3D工房 AR
      actions[2]: ＝,⋮
    - kind: toggle
      text: 音声モード（自動送信）
      on: false
    - kind: bubble
      side: right
      tone: info
      text: 戻ってきて
    - kind: chip
      text: 🎙 認識結果はテキスト化済み・未送信
      on: true
    - kind: rows
      items[2]{text,icon,note}:
        退避中のオブジェクトを呼び戻す,↩,送信後に実行
        未対応の操作,⚠,音声では直接実行しない
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        送信,accent,cursor
    - kind: text
      text: マイクは明示タップでのみ起動し、記録・送信しない
      look: muted
~~~

A text command is not a second editor: it reads and writes the same
transform the hand and the dial use. The recognised command is shown as a
parse preview first — verb, object and slots — and only applying it changes
the state; an ambiguous or unsupported command asks or refuses instead of
guessing, and every applied command can be undone.

~~~toon
ui-mock:
  title: テキストコマンドと感覚操作（同じ状態）
  chrome: window
  window_title: コマンド（テキスト精密指定）
  theme: light
  parts[7]:
    - kind: input
      leading: ⌘
      text: 五角形を x=120 y=40 角度=30° に置く
      trailing: ⏎
    - kind: table
      rows[5]:
        - [3]: 要素,解釈,状態への反映
        - [3]: 動詞,置く,変換を書き換える
        - [3]: 対象,五角形オブジェクト,選択中と同じ
        - [3]: 位置・角度,"x=120, y=40, 30°",ダイヤル・数値欄と共通
        - [3]: 形状,変更なし,局所座標のまま
    - kind: chip
      text: 適用前プレビュー（まだ状態は変わっていない）
      on: true
    - kind: rows
      items[2]{text,icon,note}:
        曖昧な指定（対象が複数）,?,聞き返して実行しない
        未対応の操作,⚠,テキストでも直接実行しない
    - kind: checklist
      items[3]{text,checked}:
        手・ダイヤル・テキストが同じ変換を読み書き,true
        適用後は元に戻すで取り消せる,true
        戻ってきて／置く／回す／等間隔に並べるが最小動詞,true
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        適用,accent,cursor
    - kind: text
      text: 数値は見本。コマンド文法は最小集合から始める
      look: muted
~~~

Switching voice mode on is an explicit, separate act — never the default.
Only then may a recognised, supported command send automatically; an
unsupported or ambiguous one still falls back to the confirmation screen,
and stopping is always one tap. Turning the mode off returns to
recognise-then-confirm.

~~~toon
ui-mock:
  title: 音声モードON（明示切替・自動送信）
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: 3D工房 AR
      actions[2]: ＝,⋮
    - kind: toggle
      text: 音声モード（自動送信）
      on: true
    - kind: chip
      text: 🎙 明示的にONにした間だけ自動送信
      on: true
    - kind: bubble
      side: right
      tone: info
      text: 戻ってきて
    - kind: rows
      items[3]{text,icon,note}:
        対応コマンド,↩,認識後に自動送信
        未対応・曖昧な発話,⚠,確認画面へ戻る
        音声モードを切る,■,いつでも1タップで停止
    - kind: toast
      text: 同じオブジェクトが同じ形で戻った
      icon: ↩
    - kind: buttons
      items[2]{label,tone,mark}:
        停止,neutral,cursor
        元に戻す,neutral,
    - kind: text
      text: 既定はOFF。マイクは明示タップでのみ起動する
      look: muted
~~~

Precise arranging is the text side of placing several objects at once:
equal spacing and alignment are numbers, not hand steadiness. The hand
still grabs and roughly places each object; the arrange command only
rewrites their transforms, never their shapes.

~~~toon
ui-mock:
  title: 精密配置（等間隔・整列）
  chrome: window
  window_title: 配置（等間隔・整列）
  theme: light
  parts[7]:
    - kind: image
      lines[4]:
        - [10]: 5,15,25,15,25,35,5,35,5,15
        - [10]: 45,15,65,15,65,35,45,35,45,15
        - [10]: 85,15,105,15,105,35,85,35,85,15
        - [4]: 5,45,105,45
      labels[3]{x,y,text}:
        25,55,間隔25
        65,55,間隔25
        55,8,上端を整列
      text: 3個を等間隔に並べ、上端をそろえる
    - kind: field
      label: 配置指定
      text: "等間隔=25 整列=上端 基準=左端"
      note: 感覚操作で置いた位置を精密に整える
    - kind: table
      rows[4]:
        - [3]: 量,現在値,指定方法
        - [3]: 間隔,"25",テキスト
        - [3]: 整列,上端,テキスト
        - [3]: 各形状,変更なし,局所座標のまま
    - kind: slider
      text: 間隔
      value: 25
    - kind: checklist
      items[3]{text,checked}:
        並べ替えは変換だけを書き換える,true
        手で動かすと等間隔は外れてよい,true
        再指定すればいつでも等間隔に戻る,true
    - kind: buttons
      items[2]{label,tone,mark}:
        元に戻す,neutral,
        適用,accent,cursor
    - kind: text
      text: 数値は見本。実測ではない
      look: muted
~~~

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

~~~toon
frames:
  title: 入力の途中と送ったあと
  frames[2]:
    - label: 入力の途中
      ui-mock:
        parts[1]{kind,text}:
          input,見やすく直して
    - label: 送ったあと
      ui-mock:
        parts[2]{kind,text,side}:
          bubble,見やすく直して,right
          bubble,この順で進めます,
~~~

The Pages capture lane checks [the fixture](../tests/fixtures/permission-check-ui-mock.toon),
a window with every part kind and long text, and a note, at 320, 360, 600 and
1280 px in both themes, for horizontal overflow, for the absence of real controls
and for the note's text contrast.

## A browser alarm with a GIF popup

A timer set in the browser ("in ten minutes") and the popup that fires
when it runs out. The GIF is chosen and compressed ahead of time and
restored losslessly at fire time, so the popup shows it at once; the
mock only draws that plan. An animated GIF itself is not a part: the
`image` placeholder stands for it (nothing in a mock animates), and
the real timing, sound and notification permission belong to the real
part, not the picture. No new part is needed for these four states;
if a moving preview were ever wanted, the smallest extension would be
an `image` variant naming a still frame, still without animation.

Setting it: presets, a custom length, and which GIF pops up.

~~~toon
ui-mock:
  title: ブラウザアラームの設定（10分後）
  chrome: browser
  window_title: アラーム
  theme: light
  parts[8]:
    - kind: text
      text: 何分後に知らせる？
      look: heading
    - kind: chip
      text: 5分
    - kind: chip
      text: 10分
      on: true
    - kind: chip
      text: 15分
    - kind: chip
      text: 30分
    - kind: field
      label: カスタム（分）
      text: "10"
      note: 1〜180分。時刻指定もできる
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        お祝い,圧縮済み,🎉,accent
        猫,圧縮済み,🐱,neutral
        なし,音だけ,🔔,neutral
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        10分後にセット,accent,cursor
~~~

Running: what is left, when it fires, and the way out.

~~~toon
ui-mock:
  title: アラームのカウントダウン中
  chrome: browser
  window_title: アラーム
  theme: light
  parts[6]:
    - kind: text
      text: "09:59"
      look: display
    - kind: progress
      text: 10分タイマー
      value: 2
    - kind: pairs
      items[3]{label,value,look}:
        発火時刻,セットから10分後,
        ポップアップ,GIF（圧縮済み・可逆返却）,
        音,オン,
    - kind: toast
      icon: ⏰
      tone: info
      text: このタブを開いたままにすると確実です
    - kind: buttons
      items[2]{label,tone,mark}:
        キャンセル,neutral,cursor
        ＋5分,neutral,
    - kind: text
      text: 残り時間は見本。実測ではない
      look: muted
~~~

Firing: the GIF popup itself, with snooze and dismiss.

~~~toon
ui-mock:
  title: 発火時のGIFポップアップ
  chrome: dialog
  window_title: ⏰ 時間です
  theme: light
  parts[5]:
    - kind: image
      art: 🎉
      text: 事前に圧縮したGIFを可逆で戻して表示（見本）
    - kind: text
      text: 10分たちました
      look: heading
    - kind: text
      text: セットした時刻から10分後です
      look: muted
    - kind: buttons
      items[3]{label,tone,mark}:
        5分スヌーズ,neutral,
        10分スヌーズ,neutral,
        閉じる,accent,cursor
    - kind: chip
      text: 音を止める
~~~

The limits, said before they bite: a closed tab or a refused
notification permission means the popup may never appear.

~~~toon
ui-mock:
  title: タブを閉じた・通知が許可されていない場合
  chrome: browser
  window_title: アラーム
  theme: light
  parts[6]:
    - kind: toast
      icon: ⚠
      tone: warning
      text: このままでは発火時に表示できないかもしれません
    - kind: checklist
      items[3]{text,checked}:
        このタブを開いたままにする,false
        通知を許可する,false
        音を鳴らす,true
    - kind: toggle
      text: 通知（ブラウザの許可）
      on: false
    - kind: text
      text: タブを閉じるとタイマーは止まります。通知がオフだと、別のタブを見ている間は気づけません
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        このままセット,neutral,
        通知を許可してセット,accent,cursor
    - kind: text
      text: 制限の文言は見本。ブラウザごとに異なる
      look: muted
~~~

## A chat over a keyboard panel

Ten screenshots (2026-12-31) split in two: the table, formula, chart,
ancestor graph and empty-scrollport screens are already drawn above under
[Charts, formulas, code and flows](#charts-formulas-code-and-flows), so
these six are the rest — a chat with the keyboard panel open under it.
Names and values are generalised; nothing here is a real keyboard, and
the panel is assembled from existing parts (`gallery` cards, `cells`
key rows, `tabs`), because there is no keyboard part. Page dots are
muted text, and a seven-entry mode row is a key row because `nav`
holds at most five.

The clipboard panel: a heading, a hint label, and four hint cards.

~~~toon
ui-mock:
  title: チャットとクリップボードのヒント
  chrome: phone
  theme: dark
  parts[10]:
    - kind: statusbar
      time: "22:47"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ＝
      avatar: ◯
      title: アシスタント
      actions[1]: 📞
    - kind: bubble
      text: スカラー量は「差」の考え方、角度は巡回群の考え方が合います
      reaction: 👍
    - kind: bubble
      side: right
      tone: warning
      text: 複数を並列にすること前提で、遠慮なくなるはやで頼むわ
    - kind: input
      leading: ＋
      text: メッセージを送る
      trailing: 🎙
    - kind: divider
      text: キーボード
    - kind: appbar
      leading: ←
      title: クリップボード
      actions[2]: ⏻,✏️
    - kind: text
      text: ヒント
      look: muted
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        ようこそ,コピーしたテキストはここに保存されます,⏻,info
        タップで貼り付け,クリップをタップすると貼り付けられます,📋,neutral
        編集アイコン,クリップを編集できます,✏️,neutral
        長押しで固定,クリップが固定されます,📌,neutral
    - kind: text
      text: ⌄
      look: muted
~~~

The keyboard toolbar menu, first page: six entries in two columns,
a chevron on the ones that open a sub-menu, dots for the page.

~~~toon
ui-mock:
  title: キーボードのツールバーメニュー（1ページ目）
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      leading: ＝
      avatar: ◯
      title: アシスタント
      actions[1]: 📞
    - kind: bubble
      side: right
      tone: warning
      text: 複数を並列にすること前提で頼むわ
    - kind: input
      leading: ＋
      text: メッセージを送る
      trailing: 🎙
    - kind: cells
      look: keys
      rows[1]:
        - [6]: ✕,GIF,✨,📋,⚙,🎙
    - kind: gallery
      columns: 2
      items[6]{title,note,art,tone}:
        翻訳,,🌐,neutral
        絵文字 ›,,😀,neutral
        テーマ ›,,🎨,neutral
        テキスト ›,,✏️,neutral
        サイズ変更,,↔️,neutral
        片手モード,,👆,neutral
    - kind: text
      text: ● ○ ○
      look: muted
    - kind: cells
      look: keys
      rows[1]:
        - [5]: あいう,😀,GIF,☆,⌫
    - kind: text
      text: 左右にスワイプでページ切り替え
      look: muted
    - kind: text
      text: ⌄
      look: muted
~~~

The same menu, second page.

~~~toon
ui-mock:
  title: キーボードのツールバーメニュー（2ページ目）
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      leading: ＝
      avatar: ◯
      title: アシスタント
      actions[1]: 📞
    - kind: bubble
      side: right
      tone: warning
      text: 複数を並列にすること前提で頼むわ
    - kind: input
      leading: ＋
      text: メッセージを送る
      trailing: 🎙
    - kind: cells
      look: keys
      rows[1]:
        - [6]: ✕,GIF,✨,📋,⚙,🎙
    - kind: gallery
      columns: 2
      items[6]{title,note,art,tone}:
        フローティング,,⌨,neutral
        キーボードを共有,,↗️,neutral
        元に戻す,,↩️,neutral
        自動入力,,🔑,neutral
        顔文字 ›,,☆,neutral
        記号 ›,,★,neutral
    - kind: text
      text: ○ ● ○
      look: muted
    - kind: cells
      look: keys
      rows[1]:
        - [5]: あいう,😀,GIF,☆,⌫
    - kind: text
      text: 左右にスワイプでページ切り替え
      look: muted
    - kind: text
      text: ⌄
      look: muted
~~~

The emoji picker: search, category tabs, a mixes row, a hand grid,
and the mode row along the bottom.

~~~toon
ui-mock:
  title: 絵文字ピッカー（絵文字ミックスと手の絵文字）
  chrome: phone
  theme: dark
  parts[10]:
    - kind: appbar
      leading: ＝
      avatar: ◯
      title: アシスタント
      actions[1]: 📞
    - kind: bubble
      side: right
      tone: warning
      text: 複数を並列にすること前提で頼むわ
    - kind: input
      leading: ＋
      text: メッセージを送る
      trailing: 🎙
    - kind: input
      leading: 🔍
      text: 検索
      trailing: 🕐
    - kind: tabs
      selected: 2
      items[5]: 🕐,😀,🧍,✨,☕
    - kind: text
      text: 絵文字ミックス
      look: muted
    - kind: cells
      look: keys
      rows[1]:
        - [6]: 🍌,🤠,🩶,🍕,🥳,›
    - kind: cells
      look: keys
      rows[3]:
        - [8]: 🦷,🦴,👀,👁,👄,🫦,👅,👃
        - [8]: 👂,🦻,🦶,🦵,🦿,🦾,💪,👏
        - [8]: 👍,👎,🫶,🙌,👐,🤲,🤝,🙏
    - kind: cells
      look: keys
      rows[1]:
        - [7]: あいう,😀,GIF,🗨,☆,★,⌫
    - kind: text
      text: ⌄
      look: muted
~~~

A bot thread: grouped messages, a reaction badge on each, and the
group label and time as dividers (a bubble has no sender or time).

~~~toon
ui-mock:
  title: ボットとのチャット（グループ表示とリアクション）
  chrome: phone
  theme: dark
  parts[10]:
    - kind: appbar
      leading: ＝
      avatar: ◯
      title: ボット
      actions[1]: 📞
    - kind: bubble
      text: 親のPRは検査で失敗しています。修正案をコメントに残しました
      reaction: 👍
    - kind: divider
      text: 2件のメッセージ
    - kind: bubble
      text: 共通部品のPRはマージ待ちです。直してもらうようコメント済み
      reaction: 👍
    - kind: divider
      text: 今日 16:34
    - kind: bubble
      text: 工房のPRは保存で失敗しました。再実行すれば通ると思います
      reaction: 👍
    - kind: bubble
      side: right
      tone: info
      text: ありがとう、再実行を頼むわ
    - kind: input
      leading: ＋
      text: ボットに聞く
      trailing: 🎙
    - kind: text
      text: 既読
      look: muted
    - kind: nav
      items[3]{label,icon}:
        ,⌂
        ,💬
        ,◯
~~~

A tools list in a browser window, each row carrying its usage
figures, with a vertical icon rail at the right edge.

~~~toon
ui-mock:
  title: ツール一覧と右端のアイコンレール
  chrome: browser
  window_title: example.com/tools
  theme: dark
  parts[2]:
    - kind: columns
      items[2]:
        - title: Tools
          wide: true
          parts[2]:
            - kind: text
              text: 🧰 Tools
              look: heading
            - kind: rows
              items[8]{text,icon,note}:
                文章生成工房,📄,回数 16・近接 0.604
                PDF工房,📕,回数 3・近接 0.543
                画像・スライド工房,🖼,回数 2・近接 0.528
                表作成工房,📊,回数 2・近接 0.528
                単位付き算出工房,🧮,回数 3・近接 0.543
                地図・地理ピン工房,📍,回数 4・近接 0.589
                単位・変換工房,🔁,回数 3・近接 0.559
                3D工房,🧊,回数 4・近接 0.559
        - title: レール
          parts[1]:
            - kind: cells
              look: keys
              chosen[1]: r5c1
              rows[6]:
                - [1]: ▦
                - [1]: 💬
                - [1]: 📁
                - [1]: 🖼
                - [1]: 💡
                - [1]: ⋯
    - kind: text
      text: 数値は見本。右端の縦アイコンレールで切り替える
      look: muted
~~~


## A vertex mutation and an explore sheet

Eight screenshots (2026-12-31) split three ways: the six GitHub
overview-space screens are already drawn above under
[A GitHub overview space](#a-github-overview-space), so these two are
the rest. Names and values are generalised. The triangle is drawn with
`image` line art in two `columns`; line art has no per-line tone, so
the green and red live in the vertex labels. The explore sheet is a
`card` over a video thumbnail, because there is no bottom-sheet part;
timestamp ranges are `rows` notes, since there is no link part.

A negative vertex index silently wrapping to the last vertex, beside
the correct triangle, with the rejection table under it.

~~~toon
ui-mock:
  title: 頂点番号の負数変異と拒否
  chrome: phone
  theme: dark
  parts[6]:
    - kind: appbar
      leading: ＝
      title: アシスタント
      actions[1]: ⋯
    - kind: text
      text: 描画境界で不正な頂点番号を拒否するよう修正した
    - kind: columns
      items[2]:
        - title: 正常な頂点指定
          parts[2]:
            - kind: image
              lines[1]:
                - [8]: 0,0,10,0,0,8,0,0
              labels[4]{x,y,text}:
                1,1,🟢0
                11,1,🟢1
                1,9,🟢2
                9,11,⚪3
              text: 頂点 (0, 1, 2)
            - kind: chip
              text: ✓ そのまま描く
              tone: success
        - title: 修正前の負数変異
          parts[2]:
            - kind: image
              lines[2]:
                - [8]: 8,10,10,0,0,8,8,10
                - [6]: 0,0,10,0,0,8
              labels[4]{x,y,text}:
                1,1,⚪0
                11,1,🔴1
                1,9,🔴2
                9,11,🔴3
              text: 頂点 (-1, 1, 2)
            - kind: chip
              text: ✕ 末尾の頂点を参照
              tone: danger
    - kind: text
      text: 負数指定が末尾の頂点を参照してしまう問題の模式図。修正後は ValueError として拒否する
      look: muted
    - kind: table
      rows[5]:
        - [3]: 変異条件,修正前,修正後
        - [3]: 負数,別頂点を参照,拒否
        - [3]: 真偽値,頂点番号として受理,拒否
        - [3]: 範囲外,IndexError,ValueError
        - [3]: 浮動小数点・文字列,TypeError,ValueError
      tones[2]{cell,tone}:
        r2c3,success
        r3c3,success
    - kind: input
      leading: ＋
      text: メッセージを送信
      trailing: 🎙
~~~

An explore sheet over a vertical video: the question as a right
bubble, a summary whose claims carry timestamp ranges, the three
sites as rows, and the ask box pinned under the sheet.

~~~toon
ui-mock:
  title: 動画の探索シート（時刻リンクと質問）
  chrome: phone
  theme: dark
  parts[7]:
    - kind: gallery
      columns: 1
      items[1]{title,note,art,tone}:
        縦動画のサムネイル,▶ 0:41 ・ 字幕つき,🎬,neutral
    - kind: card
      title: Explore or ask anything
      close: true
      parts[4]:
        - kind: bubble
          side: right
          text: サイトの情報と合わせて頼むわね
        - kind: text
          text: この動画では、便利な Web サイトが3つ紹介されています (0:00-0:03)
        - kind: rows
          items[3]{text,icon,note}:
            site-a：効果音をダウンロードできる,▶,0:04-0:16
            site-b：修理方法を解説する,▶,0:17-0:30
            site-c：部位ごとの運動方法を確認できる,▶,0:31-0:41
        - kind: text
          text: AI can make mistakes, so double-check it
          look: muted
    - kind: cells
      look: keys
      rows[1]:
        - [3]: 👍,👎,🔊
    - kind: input
      text: Ask a question...
      trailing: 🎙
    - kind: chip
      text: ✨ Ask AI
      on: true
    - kind: text
      text: 時刻はタップでその場面へ戻る想定。シートは下へ引いて閉じる
      look: muted
    - kind: nav
      items[3]{label,icon}:
        ,⌂
        ,💬
        ,◯
~~~


## Terminal (text and ANSI)

`figure_text(spec)` writes the title, then the mock as one box sized to its widest
part, so no terminal width is needed. A `window` box is rounded, with its
`window_title` in a bar above a rule (the three dots are left out); `note` is square and
`plain` dashed, as in HTML. Each part takes its own lines: a status bar and an app bar are their symbols and
title on one line, a bubble is `「text」` (right-aligned for `side: right`, in its tone's
colour, with its reaction after it), an input `[ leading text trailing ]`, buttons `[label]` in their
tone with `▶` before the one under the cursor, a menu its head with `▾` and then every
item (`✓` before the selected one), checklist items `☑` or `☐`, lines faint rules, an
image `[▨]` (`[✕]` when broken) and a chip `(text)`; chips next to each other share one line (wrapped at the box's width, at least 32 cells), as they share one wrapping row in HTML. `phone` and `browser` use the window's box, a `dialog` a
double-lined one, a `handheld`, a `tv` and a `panel` a heavy-lined one, a `watch` the window's without a bar and a `paper` a dashed one. An image with `art` is `[웃웃웃]`, one with line art is the same drawing in eight rows of braille cells, muted text is
faint, segments are `[a] | b`, a select `label [value ▾]` and gallery cards `[art] title — note`. The screen patterns are one line each unless they are lists: tabs and a navigation put the
current one in `[ ]`, radio items are `◉`/`○`, a stepper is `(✓) a ─ [2] b ─ (3) c`, pagination `‹ 1 [2] 3 ›`, a
switch `[オン ●]` or `[○ オフ]`, a slider `├────●──────┤ 40`, progress `[██████░░░░] 60%`, a rating `★★★★☆`, a toast
`▌ text` with the bar in its tone, a field its label, `[ text ]` and its note (`⚠` when wrong), rows
`(icon) text — note ›`, a table aligned columns with a rule under the header, number tiles `value  label`, an
accordion `▾`/`▸` and a divider a faint rule. Cells are aligned columns with `[ ]` round a chosen one and `×` before one that is off, pairs `label ···· value`
with a rule above a total and `~value~` for a struck one, a timeline `✓ 09:10 text`, bars `label ▕░░████░░▏ note`, a barcode a few stripes round 見本, a chart the same drawing in braille with its axis ranges and legend under it, a formula and its definitions, code behind `│`, a flow one box per line with `↓` between, boxes as bars (a height of 0 says so), and columns stand side by side with `│` between
them (one after another when they need more than 96 cells). A label on line art takes the place of the dots under it. Inside a card board, a frame, a bento card or a
hub centre the mock draws the same way, without repeating its title.
The box is measured in terminal cells, so an emoji such as 🖼 counts as two cells and the right
edge stays straight in a terminal that draws emoji wide.
