# UI mocks

`ui-mock` is a typed figure kind (`ascii-artist-figure/1`) that draws a small
screen mock: a window with a title bar, a phone, a browser, a dialog, a sticky note, a watch, a television,
a sheet of paper, a machine's panel or a bare frame, holding up to ten drawn parts (text, a status bar, an app bar, speech bubbles, an input field,
buttons, a drop-down menu, a checklist, grey placeholder lines, an image box, a chip,
and the [screen patterns](#screen-patterns): tabs, radio buttons, a breadcrumb, a
stepper, pagination, a switch, a slider, a progress bar, a rating, a toast, a labelled
field, list rows, a table, number tiles, a bottom navigation, an accordion, a divider, a card, a floating action button, a canvas, cells, priced lines, a timeline, bars, a sample barcode and columns). Nothing in it is a real
control: buttons and fields are `<span>`/`<div>`, never `<button>` or `<input>`, so a
screen reader never announces a control that cannot be used. The whole mock is one
image (`role="img"`) whose label is the title followed by every visible text in
reading order. The title is not shown on screen. Nothing blinks or types, and there
is no script, animation or transition. Like every kind in `FIGURE_KINDS`, it works as
an `ascii-figure` envelope and as a `toon` fence named `ui-mock`.

**Looking for a screen to start from?** [ui-mock-screens.md](ui-mock-screens.md) holds more than 200 everyday screens in 11
genres (food, travel, health, public services, work, development, study, games, appliances, people and money, and the
states every app has), each one a TOON fence to copy.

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

The same figure as a JSON envelope (the [fixture](../tests/fixtures/permission-check-ui-mock.toon) keeps it in TOON):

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

## When a part must work

A mock only draws. When the reader has to press, choose or fill it in, write the
[PySaiyanWeBoo](https://github.com/myon-bioinformatics/PySaiyanWeBoo) `blocks` part
instead: a real control in native HTML and CSS, from the same TOON, in HTML and in a terminal.

| Mock (`kind` or `chrome`) | Real `blocks` part |
| --- | --- |
| `tabs`, `segments` | `tabs`; `look: segments` for a segmented row |
| `select` | `tabs` with `look: select` (a native pull-down that shows the chosen panel) |
| `radio`, `chip` | `filter` (`one: true` for a single choice): narrows the list under it |
| `toggle` | `switch`: shows its `blocks` while on, `off` while off |
| `checklist` | `checklist` |
| `accordion` | `accordion`; `one: true` keeps one open |
| `menu` | `menu`: a button that opens a list of links |
| `nav` | `nav`; `look: sticky` stays at the top |
| `breadcrumb` | `breadcrumb` |
| `pagination` | `pager`: 前へ / 次へ links |
| `buttons` | `links` with `look: buttons` |
| `input` | `search`: a real form to an outside search |
| `field`, `slider` | `params` (`fields`, `controls`): real inputs that need a page script to act on them |
| `rows` | `list` with an `href` per row |
| `gallery`, `card` | `gallery` (scrolls sideways; `look: wide` for cards that hold `blocks`), `card` with `action` and `href` |
| `bubble`, `toast`, `rating`, `stepper`, `progress`, `stats`, `table`, `divider` | `bubbles`, `notice`, `rating`, `stepper`, `progress`, `stats`, `table`, `divider` (shown, not pressed) |
| chrome `window`, `phone`, `browser` | `screen` with the same `chrome`, around real parts |
| chrome `dialog` | `dialog`: a button that opens it |
| `text`, `image`, `canvas` | `text`, `image`, `output` |
| `cells` with something to choose, `pairs` with a total | `tally`: choose or count, and the number chosen and the total follow |
| `cells` as a table, `pairs` | `table`, `kv` |
| `timeline` | `stepper` with `look: timeline` |
| `bars` | `progress` per bar, or a DRAgoWing graph |
| `columns` | `gallery` with `look: wide`: cards that hold `blocks`, side by side |
| `statusbar`, `appbar`, `fab`, `lines`, `barcode`; chrome `note`, `handheld`, `watch`, `tv`, `paper`, `panel`, `plain` | none: keep the picture (`barcode` is drawn so that no reader can read it) |

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required. Not shown; it starts the image label. |
| `chrome` | `window` (default: a title bar with three decorative dots), `phone` (a narrow rounded screen with a notch), `browser` (dots and an address pill), `dialog` (a raised box with a ✕), `handheld` (a game handheld: a direction pad at the left, two round keys at the right and the parts on its screen; no title), `note` (a yellow sticky note), `watch` (a small round-cornered face), `tv` (a wide set with a thick bezel, for a screen on a wall or a departure board), `paper` (a torn-edged sheet, for a receipt or a ticket), `panel` (a machine's front with a name plate, for a kiosk or an appliance) or `plain` (a dashed frame only). |
| `window_title` | Optional text in the bar: the window title, the phone's screen title, the browser's address, the dialog's title or the panel's name plate. Not with the other frames. |
| `theme` | Optional `light` or `dark`, fixing the mock's own colours instead of following the page; `auto` is the same as leaving it out. Not with `note` or `paper`, whose colours are fixed. |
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
| `chip` | `text` in a small pill, such as ↺ 戻す. Chips written one after another flow in one row and wrap. |

### Screen patterns

These parts draw a common screen pattern so that a design can be tried as a picture
before any of it becomes a real display feature. `selected` is always an item number
from 1.

| `kind` | Fields |
| --- | --- |
| `tabs` | `items`: 2 to 5 strings. `selected` (default 1) is bold with a bar under it. |
| `radio` | `items`: 2 to 5 strings. `selected` is ◉, the others ○; with no `selected` none is chosen. |
| `breadcrumb` | `items`: 2 to 5 strings joined by ›; the last one is bold (the current page). |
| `stepper` | `items`: 2 to 5 step names in numbered circles. Steps before `selected` (default 1) show ✓; the selected one is bold with a thick ring. |
| `pagination` | `count` 2 to 9 pages between ‹ and ›. `selected` (default 1) has a thick border. |
| `toggle` | `text` and `on` (default false). The switch says オン with a filled knob at the right, or オフ with a hollow knob at the left in a dashed pill. |
| `slider` | `value` 0 to 100 on a track with a knob, the number at the right. Optional `text` above. |
| `progress` | `value` 0 to 100 as a filled bar with the percentage at the right. Optional `text` above. |
| `rating` | `value` 0 to 5 as ★ and ☆. Optional `text` after the stars. |
| `toast` | `text` in a notice with a bar in its `tone` (default `neutral`) and an optional `icon` (1 or 2 characters). |
| `field` | `label` above a field box with optional `text`, and an optional `note` under it. `invalid: true` makes the box dashed and puts ⚠ before the note. |
| `rows` | `items`: 1 to 8 of `{text, icon, note}`: a round icon (1 or 2 characters; an empty circle without one), the text, a small note at the right and ›. |
| `table` | `rows`: 2 to 8 rows of the same 2 to 5 cells; the first row is the header. |
| `stats` | `items`: 1 to 4 of `{label, value}` as number tiles. |
| `nav` | `items`: 2 to 5 of `{label, icon}` as a bottom navigation; either field may stand alone, so an icon-only bar is fine. `selected` (default 1) is bold with a bar above it. |
| `accordion` | `items`: 1 to 5 of `{text, open}`. An open item shows ▾ and two grey lines; a closed one ▸. |
| `divider` | A rule, with optional `text` in its middle. |
| `segments` | `items`: 2 to 4 strings as a segmented control. `selected` (default 1) is bold in a bordered pill. |
| `select` | `items`: 1 to 3 strings, each a closed drop-down showing that value and ▾, after an optional `text` label. |
| `card` | `title`, with optional `text`, `note`, `action` and `tone`. |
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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
    - kind: segments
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

## Everyday screens by genre

Screens of the kinds of apps and terminals people meet every day, drawn with the same parts. Every name, shop,
team and number is made up. A number pad, a seat map, a month, a timetable are `cells`; a chart of levels is `bars`;
a receipt is `pairs`; a kiosk is `chrome: panel`. `canvas` art remains in 12 places, for what no part draws yet:
code, a diff, a terminal, log lines, JSON, a waveform, a rain map. [ui-mock-screens.md](ui-mock-screens.md) is the larger catalogue.

### Shopping and paying (20)

A food-delivery ordering screen with category chips, a dish list, a delivery estimate and a sticky cart button:

~~~toon
ui-mock:
  title: フードデリバリーの注文
  chrome: phone
  theme: light
  parts[9]:
    - kind: statusbar
      time: "12:04"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ‹
      title: こもれび食堂
      actions[2]: 🔍,♡
    - kind: stats
      items[3]{label,value}:
        お届け,25分
        配達料,¥150
        評価,★4.6
    - kind: chip
      text: 🍱 定食
    - kind: chip
      text: 🍜 めん
    - kind: chip
      text: 🥗 サラダ
    - kind: rows
      items[4]{text,icon,note}:
        からあげ定食,🍗,¥880
        さばの塩焼き定食,🐟,¥920
        野菜たっぷりうどん,🍜,¥760
        豆腐サラダ,🥗,¥540
    - kind: toast
      icon: 🛵
      tone: info
      text: あと ¥320 で配達料が無料
    - kind: buttons
      items[1]{label,tone,mark}:
        🛒 2点 ¥1640 を注文へ,accent,cursor
~~~

A restaurant table-side tablet with category tabs, a photo grid of dishes, a quantity row and call-staff buttons:

~~~toon
ui-mock:
  title: 卓上タブレットのセルフオーダー
  chrome: window
  window_title: テーブル 12 ・ 2名さま
  theme: dark
  parts[7]:
    - kind: tabs
      selected: 2
      items[5]: おすすめ,にぎり,一品,ドリンク,デザート
    - kind: gallery
      columns: 4
      items[8]{title,note,art,tone}:
        まぐろ,¥180,🍣,accent
        サーモン,¥160,🍣,neutral
        えび,¥140,🦐,neutral
        たまご,¥120,🍳,neutral
        いか,¥140,🦑,neutral
        ほたて,¥220,🐚,neutral
        いくら,¥260,🟠,neutral
        かっぱ巻,¥120,🥒,neutral
    - kind: divider
      text: まぐろ を選択中
    - kind: buttons
      items[3]{label,tone,mark}:
        －,neutral,
        2 皿,neutral,
        ＋,accent,cursor
    - kind: toggle
      text: わさび抜き
      on: false
    - kind: pairs
      items[3]{label,value,look}:
        注文済み,8皿,
        残り時間,62分,muted
        ここまでのお会計,"¥1,480",total
    - kind: buttons
      items[3]{label,tone,mark}:
        🔔 店員を呼ぶ,warning,
        📋 注文履歴,neutral,
        ✅ 注文する,success,
~~~

A flea-market listing form with photo slots, title and price fields, condition and shipping pull-downs and the fee breakdown:

~~~toon
ui-mock:
  title: フリマの出品フォーム
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ✕
      title: 出品する
      actions[1]: 💾
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        1枚目,表紙,📷,accent
        2枚目,,🖼,neutral
        3枚目,,🖼,neutral
        追加,あと7枚,＋,neutral
    - kind: field
      label: 商品名
      text: 木のスツール（ナチュラル）
      note: 13 / 40 文字
    - kind: select
      text: 状態と発送
      items[3]: 目立った傷なし,送料込み,2〜3日で発送
    - kind: field
      label: 価格
      text: ¥200
      note: ¥300 以上で入力してください
      invalid: true
    - kind: pairs
      items[3]{label,value,look}:
        価格（¥300 のとき）,¥300,
        販売手数料 10%,－¥30,muted
        販売利益,¥270,total
    - kind: toggle
      text: 値下げの相談を受ける
      on: true
    - kind: checklist
      items[2]{text,checked}:
        禁止されている品ではない,true
        写真は自分で撮った,false
    - kind: buttons
      items[2]{label,tone,mark}:
        下書き,neutral,
        出品する,danger,cursor
~~~

An auction item page with the current price shown large, a countdown, a price-history line, bid-amount keys and the bid history:

~~~toon
ui-mock:
  title: オークションの入札
  chrome: browser
  window_title: auction.example.com/item/0042
  theme: light
  parts[9]:
    - kind: breadcrumb
      items[3]: カメラ,フィルムカメラ,二眼レフ（動作品）
    - kind: text
      text: "¥12,500"
      look: display
    - kind: stats
      items[3]{label,value}:
        入札,14件
        残り,2時間08分
        ウォッチ,37人
    - kind: image
      lines[2]:
        - [6]: 0,60,0,0,160,0
        - [16]: 0,8,35,8,35,22,75,22,75,36,115,36,115,52,160,52
      dots[1]:
        - [3]: 160,52,3
      labels[4]{x,y,text}:
        16,16,"¥3,000"
        134,60,"¥12,500"
        14,-8,12/21
        150,-8,いま
      text: 価格の動き（7日間）
    - kind: cells
      look: keys
      rows[1]:
        - [3]: "¥13,000","¥13,500","¥14,000"
      chosen[1]: "¥13,000"
    - kind: toggle
      text: 上限まで自動で入札する
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        ♡ ウォッチ,neutral,
        🔨 入札する,accent,cursor
    - kind: table
      rows[4]:
        - [3]: 入札者,金額,時刻
        - [3]: a***3,"¥12,500","20:41"
        - [3]: k***7,"¥12,000","20:15"
        - [3]: a***3,"¥11,500","19:58"
    - kind: toast
      icon: ⏰
      tone: warning
      text: ¥500 きざみ。終了5分前の入札で5分延長されます
~~~

A coupon wallet with usable / used segments, ticket-like coupon cards with expiry and a barcode shown at the register:

~~~toon
ui-mock:
  title: クーポン一覧
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: クーポン
      actions[1]: ⓘ
    - kind: segments
      selected: 1
      items[3]: 使える 3,使用済み,期限切れ
    - kind: card
      title: 🎫 全品 10% OFF
      text: "2,000円以上のお買い物で"
      note: 12/31 まで
      action: 使う
      tone: accent
    - kind: card
      title: 🥤 ドリンク1杯 無料
      text: パンを2点以上お買い上げで
      note: あと2日
      action: 使う
      tone: warning
    - kind: card
      title: 🚚 送料無料
      text: オンライン注文のみ
      note: 1/15 まで
      action: 使う
      tone: info
    - kind: divider
      text: ✂ ─ ─ レジで見せる ─ ─ ✂
    - kind: barcode
      text: 見本 0000 1234 5678
    - kind: progress
      text: 画面を閉じるまで 0:42
      value: 70
~~~

A stamp-style loyalty card with a stamp grid, progress to the next reward, the point balance and recent history:

~~~toon
ui-mock:
  title: ポイントカード
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      leading: ☰
      title: つばめベーカリー
      avatar: 🐦
      actions[1]: 🔔
    - kind: cells
      rows[2]:
        - [5]: 印,印,印,印,印
        - [5]: 印,印,8,9,10 🎁パン
      tones[2]{cell,tone}:
        印,danger
        10 🎁パン,warning
    - kind: text
      text: スタンプ 7 / 10 ・ 会員 No. 0000-0000-0042
      look: muted
    - kind: progress
      text: あと3個でパン1個プレゼント
      value: 70
    - kind: stats
      items[3]{label,value}:
        ポイント,"1,280"
        ランク,シルバー
        有効期限,3/31
    - kind: rows
      items[3]{text,icon,note}:
        お買い物 ¥860,＋,8pt
        スタンプ 1個,●,12/27
        クーポンと交換,－,300pt
    - kind: toast
      icon: 🎂
      tone: success
      text: お誕生月はポイント3倍
    - kind: buttons
      items[2]{label,tone,mark}:
        🎁 交換する,neutral,
        ▦ カードを見せる,accent,cursor
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        ホーム,⌂
        カード,💳
        クーポン,🎫
        店舗,📍
~~~

A QR-code payment screen that shows the code and barcode to the cashier, with the balance, a refresh timer and a pay / scan switch:

~~~toon
ui-mock:
  title: QRコード決済
  chrome: phone
  theme: light
  parts[8]:
    - kind: statusbar
      time: "18:32"
      icons[3]: 📶,🛜,🔋
    - kind: segments
      selected: 1
      items[2]: 見せて払う,読み取って払う
    - kind: barcode
      text: 見本 0000 0000 0000 0042
    - kind: barcode
      look: qr
      text: レジで見せる（見本）
    - kind: progress
      text: コードの更新まで 0:48
      value: 80
    - kind: stats
      items[2]{label,value}:
        残高,"¥3,420"
        今月のポイント,128pt
    - kind: buttons
      items[3]{label,tone,mark}:
        ＋ チャージ,accent,
        ⇄ 送る,neutral,
        🧾 履歴,neutral,
    - kind: toast
      icon: ☀
      tone: neutral
      text: 画面を明るくしています
~~~

A web shop cart with line items and quantity steppers, a coupon code field, receipt-style totals and a proceed-to-checkout button:

~~~toon
ui-mock:
  title: カートの中身
  chrome: browser
  window_title: shop.example.com/cart
  theme: light
  parts[8]:
    - kind: stepper
      selected: 1
      items[4]: カート,お届け先,お支払い,完了
    - kind: table
      rows[4]:
        - [4]: 商品,数量,単価,小計
        - [4]: 🧦 ウールの靴下,－ 2 ＋,¥980,"¥1,960"
        - [4]: ☕ マグカップ 白,－ 1 ＋,"¥1,400","¥1,400"
        - [4]: 🕯 キャンドル,－ 1 ＋,¥860,¥860
    - kind: field
      label: クーポンコード
      text: FUYU300
      note: 300円引きを適用しました
    - kind: toggle
      text: ギフト包装（＋¥200）
      on: false
    - kind: pairs
      items[4]{label,value,look}:
        小計,"¥4,220",
        クーポン FUYU300,－¥300,
        送料,¥0,muted
        合計（税込）,"¥3,920",total
    - kind: toast
      icon: 🚚
      tone: success
      text: 送料無料の対象です
    - kind: chip
      text: ♡ あとで買う 1点
    - kind: buttons
      items[2]{label,tone,mark}:
        買い物を続ける,neutral,
        レジへ進む,accent,cursor
~~~

A checkout step where one payment method is chosen from a radio list, with a saved-card summary and the amount to pay:

~~~toon
ui-mock:
  title: 支払い方法の選択
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: お支払い
    - kind: stepper
      selected: 3
      items[4]: カート,お届け先,お支払い,完了
    - kind: radio
      selected: 1
      items[5]: 💳 クレジットカード,▦ コード決済,🏪 コンビニ払い,📦 代金引換,🏦 銀行振込
    - kind: card
      title: 💳 •••• •••• •••• 0000
      text: 有効期限 00/00 ・ 名義 YAMADA
      note: 登録済み
      action: 変更
      tone: info
    - kind: select
      text: お支払い回数
      items[1]: 1回払い
    - kind: toggle
      text: "ポイントを使う（1,280pt）"
      on: false
    - kind: pairs
      items[3]{label,value,look}:
        商品と送料,"¥3,920",
        手数料,¥0,muted
        お支払い額,"¥3,920",total
    - kind: buttons
      items[1]{label,tone,mark}:
        🔒 注文を確定する,accent,cursor
~~~

A parcel tracking screen with a delivery stepper, a vertical event timeline, the expected time and redelivery actions:

~~~toon
ui-mock:
  title: 注文の配送状況
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 配送状況
      actions[1]: ↻
    - kind: card
      title: 🚚 配達中
      text: "本日 14:00〜16:00 にお届け"
      note: 伝票 0000-0000-0042
      tone: success
    - kind: stepper
      selected: 3
      items[4]: 受付,発送,配達中,お届け
    - kind: timeline
      items[5]{time,text,note,state}:
        "12/27 15:30",荷物を受付,,done
        "12/27 21:05",中継センターを通過,,done
        "12/28 06:40",営業所に到着,みなと営業所,done
        "12/28 09:12",配達に出発,あと3件でお伺いします,now
        "14:00〜16:00",お届けの予定,,todo
    - kind: image
      art: 🗺
      text: 配達員はあと3件でお伺いします
    - kind: select
      text: 受け取り方法
      items[1]: 玄関前に置く
    - kind: buttons
      items[2]{label,tone,mark}:
        📅 日時を変える,neutral,
        📦 置き配にする,accent,
    - kind: toast
      icon: 🔔
      tone: info
      text: 到着の10分前にお知らせします
~~~

A return-request wizard with the item, a reason choice, a pre-return checklist and how the refund comes back:

~~~toon
ui-mock:
  title: 返品の手続き
  chrome: browser
  window_title: shop.example.com/returns/new
  theme: light
  parts[8]:
    - kind: breadcrumb
      items[3]: 注文履歴,注文 #0042,返品
    - kind: stepper
      selected: 2
      items[4]: 商品を選ぶ,理由,返送方法,確認
    - kind: card
      title: 👟 スニーカー 26.0cm
      text: 12/20 お届け ・ ¥6,800
      note: 返品期限 1/19
      tone: neutral
    - kind: radio
      selected: 2
      items[4]: 傷や汚れがあった,サイズが合わない,注文と違う商品,気が変わった
    - kind: field
      label: くわしく（任意）
      text: 少し小さく感じました
    - kind: checklist
      items[3]{text,checked}:
        未使用で、タグが付いている,true
        元の箱に入れられる,true
        付属品がそろっている,false
    - kind: select
      text: 返金の方法
      items[1]: 元の支払い方法へ
    - kind: buttons
      items[2]{label,tone,mark}:
        戻る,neutral,
        返送方法へ,accent,cursor
~~~

A review dialog with a star rating, quick tag chips, a comment field, a photo slot and a nickname switch:

~~~toon
ui-mock:
  title: レビュー投稿
  chrome: dialog
  window_title: レビューを書く
  theme: light
  parts[9]:
    - kind: image
      art: ☕
      text: マグカップ 白
    - kind: rating
      value: 4
      text: よい
    - kind: chip
      text: 👍 使いやすい
    - kind: chip
      text: 🎨 色がきれい
    - kind: chip
      text: 📦 梱包がていねい
    - kind: field
      label: 感想
      text: 手になじむ形で、毎朝使っています。
      note: 17 / 500 文字
    - kind: gallery
      columns: 4
      items[2]{title,note,art,tone}:
        写真1,,🖼,neutral
        追加,あと4枚,＋,neutral
    - kind: toggle
      text: ニックネームで投稿する
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        投稿する,accent,cursor
~~~

A household-budget month summary with income / expense tiles, a category bar chart, budget progress and recent entries:

~~~toon
ui-mock:
  title: 家計簿の月まとめ
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 12月
      actions[2]: ›,📅
    - kind: stats
      items[3]{label,value}:
        収入,"¥248,000"
        支出,"¥176,400"
        残り,"¥71,600"
    - kind: bars
      items[6]{label,value,note,tone}:
        🏠 住まい,41,"¥72,000",info
        🍚 食費,25,"¥43,800",warning
        💡 光熱,9,"¥15,200",info
        🚃 交通,6,"¥11,400",info
        🎈 娯楽,11,"¥19,000",danger
        📦 ほか,9,"¥15,000",info
    - kind: progress
      text: "食費の予算 ¥45,000"
      value: 97
    - kind: toast
      icon: ⚠
      tone: warning
      text: "食費は予算まで あと ¥1,200"
    - kind: rows
      items[3]{text,icon,note}:
        スーパー,🛒,"－¥2,340"
        電気料金,💡,"－¥6,820"
        給与,💼,"＋¥248,000"
    - kind: fab
      icon: ＋
      label: 記録
      tone: accent
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        まとめ,◔
        入力,✎
        予算,🎯
        設定,⚙
~~~

A subscription manager listing active plans with the next billing dates, the monthly total and a cancel flow entry:

~~~toon
ui-mock:
  title: サブスクの管理
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 定期購入
      actions[1]: ＋
    - kind: stats
      items[2]{label,value}:
        毎月の合計,"¥3,460"
        契約中,4件
    - kind: rows
      items[4]{text,icon,note}:
        🎬 えいがの森 ¥980,▶,1/05 更新
        🎵 おとの泉 ¥780,♪,1/12 更新
        ☁ そら保管 200GB ¥400,☁,1/20 更新
        📰 あさ刊デジタル ¥1300,✎,無料期間 あと3日
    - kind: toast
      icon: ⏳
      tone: warning
      text: "あさ刊デジタルは 12/31 から有料になります"
    - kind: divider
      text: 🎬 えいがの森
    - kind: toggle
      text: 更新の3日前に知らせる
      on: true
    - kind: select
      text: プラン
      items[1]: スタンダード（月払い）
    - kind: buttons
      items[2]{label,tone,mark}:
        一時停止,neutral,
        解約する,danger,
~~~

A pricing page with a monthly / yearly switch, three plan cards with the recommended one marked, and a feature comparison table:

~~~toon
ui-mock:
  title: 料金プランの比較
  chrome: browser
  window_title: sora-hokan.example.com/plans
  theme: light
  parts[6]:
    - kind: text
      text: あなたに合うプランを選ぶ
      look: heading
    - kind: segments
      selected: 2
      items[2]: 月払い,年払い（2か月分お得）
    - kind: columns
      items[3]:
        - title: 🌱 フリー
          parts[2]:
            - kind: text
              text: ¥0
              look: display
            - kind: text
              text: 5GB ・ 1人
              look: muted
        - title: ⭐ スタンダード
          parts[3]:
            - kind: text
              text: ¥400
              look: display
            - kind: text
              text: 月あたり ・ 200GB ・ 1人
              look: muted
            - kind: chip
              text: ⭐ いちばん選ばれています
        - title: 👪 ファミリー
          parts[2]:
            - kind: text
              text: ¥900
              look: display
            - kind: text
              text: 月あたり ・ 2TB ・ 6人まで
              look: muted
    - kind: table
      rows[5]:
        - [4]: 機能,フリー,スタンダード,ファミリー
        - [4]: 容量,5GB,200GB,2TB
        - [4]: 人数,1人,1人,6人まで
        - [4]: 自動バックアップ,－,✓,✓
        - [4]: 30日前に戻す,－,✓,✓
    - kind: accordion
      items[3]{text,open}:
        途中でプランを変えられますか？,true
        解約はいつでもできますか？,false
        支払い方法は？,false
    - kind: buttons
      items[2]{label,tone,mark}:
        まずは無料で,neutral,
        スタンダードにする,accent,cursor
~~~

A paper invoice sheet with the issuer and recipient, the amount shown large, the line-item table, tax and total, the due date and a paid / unpaid status:

~~~toon
ui-mock:
  title: 請求書
  chrome: paper
  parts[8]:
    - kind: text
      text: 御 請 求 書
      look: heading
    - kind: text
      text: No. 2026-0042 ・ 発行日 2026/12/28
      look: muted
    - kind: card
      title: 株式会社みかん商店 御中
      text: 下記のとおりご請求申し上げます。
      note: 発行 こもれびデザイン室
      tone: neutral
    - kind: text
      text: "¥132,000"
      look: display
    - kind: table
      rows[4]:
        - [4]: 品目,数量,単価,金額
        - [4]: パンフレットのデザイン,"1","¥80,000","¥80,000"
        - [4]: 写真の撮影,"2","¥15,000","¥30,000"
        - [4]: 修正の対応,"2","¥5,000","¥10,000"
    - kind: pairs
      items[3]{label,value,look}:
        小計,"¥120,000",
        消費税 10%,"¥12,000",muted
        ご請求金額（税込）,"¥132,000",total
    - kind: pairs
      items[3]{label,value}:
        お支払い期限,2027/01/31
        お振込先,みかん銀行 ひまわり支店
        口座,普通 0000000
    - kind: toast
      icon: ⏳
      tone: warning
      text: 未払い ・ 期限まで 34日
~~~

A side-by-side product comparison with thumbnails, a spec table, ratings, a differences-only switch and add-to-cart buttons:

~~~toon
ui-mock:
  title: 商品の比較
  chrome: browser
  window_title: shop.example.com/compare
  theme: light
  parts[8]:
    - kind: breadcrumb
      items[3]: 家電,掃除機,比較（3点）
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        かるがる S,"¥19,800",🧹,neutral
        しずか M,"¥27,800",🧹,accent
        ぱわふる L,"¥39,800",🧹,neutral
    - kind: toggle
      text: ちがう項目だけ見る
      on: false
    - kind: table
      rows[6]:
        - [4]: 項目,かるがる S,しずか M,ぱわふる L
        - [4]: 重さ,1.1kg,1.6kg,2.4kg
        - [4]: 連続運転,20分,40分,60分
        - [4]: 音の大きさ,68dB,54dB,70dB
        - [4]: 充電,3時間,3時間,4時間
        - [4]: 保証,1年,1年,3年
    - kind: rating
      value: 4
      text: しずか M（212件）
    - kind: chip
      text: ✕ かるがる S
    - kind: chip
      text: ＋ 商品を追加
    - kind: buttons
      items[3]{label,tone,mark}:
        🛒 S,neutral,
        🛒 M,accent,cursor
        🛒 L,neutral,
~~~

A wish list with a sort pull-down, a product grid showing price drops and stock, a share switch and move-to-cart actions:

~~~toon
ui-mock:
  title: ほしい物リスト
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ほしい物 6点
      actions[2]: ↗,⋯
    - kind: select
      items[2]: 追加が新しい順,すべての状態
    - kind: chip
      text: ↓ 値下げ 2
    - kind: chip
      text: ⚠ 在庫わずか 1
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        ランタン,"¥3,200 ↓12%",🏮,success
        ひざ掛け,"¥2,480",🧣,neutral
        保温ボトル,残り2点,🍶,warning
        折りたたみ椅子,売り切れ,🪑,danger
    - kind: toggle
      text: 家族とリストを共有
      on: true
    - kind: toast
      icon: ↓
      tone: success
      text: ランタンが ¥440 値下がりしました
    - kind: buttons
      items[2]{label,tone,mark}:
        ✓ 選ぶ,neutral,
        🛒 すべてカートへ,accent,
~~~

A back-in-stock notification dialog for a sold-out item, with a colour-and-size stock grid, a mail field and the notification channel:

~~~toon
ui-mock:
  title: 再入荷のお知らせ登録
  chrome: dialog
  window_title: 再入荷をお知らせ
  theme: light
  parts[8]:
    - kind: image
      art: 🪑
      text: 折りたたみ椅子
    - kind: toast
      icon: ✕
      tone: danger
      text: ただいま売り切れです
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [4]: 色＼サイズ,S,M,L
        - [4]: 🟢 グリーン,○,売切,残2
        - [4]: 🟤 ブラウン,無,○,○
      chosen[1]: 売切
      off[1]: 無
      tones[2]{cell,tone}:
        売切,danger
        残2,warning
    - kind: radio
      selected: 1
      items[2]: ✉ メールで知らせる,🔔 アプリの通知で知らせる
    - kind: field
      label: メールアドレス
      text: taro@example
      note: メールアドレスの形を確かめてください
      invalid: true
    - kind: checklist
      items[2]{text,checked}:
        値下げのときも知らせる,true
        似た商品のおすすめも受け取る,false
    - kind: text
      text: 入荷から24時間は取り置きされません。お知らせは1回だけ届きます。
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        閉じる,neutral,
        登録する,accent,cursor
~~~

A store locator with a postcode search, service filter chips, a pin map and a distance-sorted store list with opening hours:

~~~toon
ui-mock:
  title: 近くの店舗検索
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 店舗をさがす
      actions[1]: ◎
    - kind: input
      leading: 📍
      text: 000-0000 または 町の名前
      trailing: 🔍
    - kind: chip
      text: 🟢 営業中
    - kind: chip
      text: 🅿 駐車場
    - kind: chip
      text: 📦 店舗受け取り
    - kind: image
      lines[6]:
        - [4]: 0,25,160,25
        - [4]: 0,60,160,60
        - [4]: 45,0,45,80
        - [4]: 115,0,115,80
        - [10]: 60,32,105,32,105,53,60,53,60,32
        - [8]: 0,78,50,72,110,76,160,70
      dots[5]:
        - [3]: 30,42,5
        - [3]: 45,25,3
        - [3]: 22,60,3
        - [3]: 115,60,3
        - [3]: 140,25,3
      labels[7]{x,y,text}:
        30,33,◎ 現在地
        56,18,① 250m
        22,68,② 480m
        126,52,③ 620m
        146,17,④ 900m
        82,43,公園
        82,84,～ 川 ～
      text: 現在地から 1km
    - kind: segments
      selected: 1
      items[2]: 近い順,営業時間が長い順
    - kind: rows
      items[4]{text,icon,note}:
        ① みなと通り店,🟢,250m
        ② 川ぞい店,🟢,480m
        ③ 公園前店,🔴,"620m 9:00〜"
        ④ 駅南店,🟢,900m
    - kind: buttons
      items[2]{label,tone,mark}:
        📞 電話,neutral,
        🧭 道順,accent,cursor
~~~

### Travel, booking and public terminals (21)

A hotel search screen with destination, dates, quick filters and result cards with a rating:

~~~toon
ui-mock:
  title: ホテルの空室検索
  chrome: phone
  theme: light
  parts[9]:
    - kind: statusbar
      time: "9:41"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ‹
      title: 宿をさがす
      actions[1]: ♡
    - kind: field
      label: 行き先
      text: みなと温泉
    - kind: select
      text: 日程と人数
      items[3]: 1/16 から,2泊,大人2名
    - kind: chip
      text: ♨ 温泉
    - kind: chip
      text: 🍳 朝食付き
    - kind: card
      title: 海風ホテルみなと
      text: "1泊 12,800円から・駅から徒歩8分"
      note: 残り2室
      action: 空室を見る
      tone: info
    - kind: rating
      value: 4
      text: 口コミ 128件
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        さがす,🔍
        予約,🧳
        保存,♡
        設定,⚙
~~~

A mobile boarding pass with flight facts, a barcode and a gate-change notice:

~~~toon
ui-mock:
  title: デジタル搭乗券
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 搭乗券
      actions[1]: ⤴
    - kind: text
      text: みなと ✈ はるかぜ
      look: display
    - kind: text
      text: あおぞら航空 AZ 204 便・1月16日・山田 太郎 様
      look: muted
    - kind: cells
      look: grid
      header: true
      rows[2]:
        - [4]: 搭乗口,座席,搭乗,出発
        - [4]: 12,23A,"10:05","10:30"
      tones[1]{cell,tone}:
        r2c1,warning
    - kind: stepper
      selected: 2
      items[3]: チェックイン,保安検査,搭乗
    - kind: barcode
      text: 搭乗口でかざしてください（見本）
    - kind: toast
      icon: ⚠
      tone: warning
      text: 搭乗口が 14 から 12 に変わりました
    - kind: buttons
      items[2]{label,tone,mark}:
        ウォレットに追加,accent,cursor
        座席を変更,neutral,
~~~

A ride-hailing screen with pickup and destination, a small route map, a large countdown, vehicle choice and the arriving driver:

~~~toon
ui-mock:
  title: 配車の手配
  chrome: phone
  theme: light
  parts[8]:
    - kind: input
      leading: ◉
      text: 現在地・みどり町2丁目
      trailing: ✕
    - kind: input
      leading: ⚑
      text: みなと市民ホール
      trailing: ＋
    - kind: image
      lines[5]:
        - [4]: 0,20,160,20
        - [4]: 0,60,160,60
        - [4]: 40,0,40,80
        - [4]: 110,0,110,80
        - [8]: 10,60,110,60,110,20,150,20
      dots[3]:
        - [3]: 10,60,4
        - [3]: 70,60,7
        - [3]: 150,20,4
      labels[4]{x,y,text}:
        14,72,乗車地
        70,46,車
        75,9,みなと通り
        140,32,市民ホール
      text: 太い丸が車・目的地まで 2.4km
    - kind: text
      text: あと 4分
      look: display
    - kind: radio
      selected: 1
      items[3]: "ふつう 1,480円","ワゴン 2,100円","ハイヤー 3,200円"
    - kind: card
      title: 白のセダン・みなと 000 あ 00-00
      text: 運転手 山田さん・★4.9
      note: お迎えに向かっています
      action: 連絡する
      tone: success
    - kind: select
      text: 支払い
      items[1]: カード 末尾0000
    - kind: buttons
      items[2]{label,tone,mark}:
        配車を確定,accent,cursor
        キャンセル,neutral,
~~~

A cinema booking step where seats are picked on a seat map with sold seats struck out and a price summary:

~~~toon
ui-mock:
  title: 映画館の座席選択
  chrome: browser
  window_title: cinema.example.com/seats
  theme: dark
  parts[8]:
    - kind: breadcrumb
      items[3]: 作品,上映時間,座席
    - kind: stepper
      selected: 2
      items[4]: 時間,座席,券種,支払い
    - kind: text
      text: "星くずの航海・1月16日 18:40・スクリーン3"
      look: muted
    - kind: divider
      text: スクリーン
    - kind: cells
      rows[5]:
        - [11]: A1,A2,A3,A4,A5,"",A6,A7,A8,A9,A10
        - [11]: B1,B2,B3,B4,B5,"",B6,B7,B8,B9,B10
        - [11]: C1,C2,C3,C4,C5,"",C6,C7,C8,C9,C10
        - [11]: D1,D2,D3,D4,D5,"",D6,D7,D8,D9,D10
        - [11]: E1,E2,E3,E4,E5,"",E6,E7,E8,E9,E10
      chosen[2]: D4,D5
      off[12]: A4,A5,B3,B4,B5,B6,C8,C9,E1,E2,E9,E10
    - kind: text
      text: 太い枠は選んだ席、線で消した席は販売済み
      look: muted
    - kind: pairs
      items[3]{label,value,look}:
        D4 一般,"1,900円",
        D5 一般,"1,900円",
        合計 2枚,"3,800円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        券種へ進む,accent,cursor
        選び直す,neutral,
~~~

A salon booking flow choosing the menu, the day and an open time slot for a stylist, with the total:

~~~toon
ui-mock:
  title: 美容院の予約
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ヘアサロンこもれび
      actions[1]: ☎
    - kind: stepper
      selected: 2
      items[3]: メニュー,日時,確認
    - kind: checklist
      items[3]{text,checked}:
        "カット 4,400円",true
        "カラー 6,600円",true
        "トリートメント 2,200円",false
    - kind: segments
      selected: 2
      items[4]: 16金,17土,18日,19月
    - kind: cells
      look: keys
      rows[4]:
        - [4]: "10:00","10:30","11:00","11:30"
        - [4]: "13:00","13:30","14:00","14:30"
        - [4]: "15:00","15:30","16:00","16:30"
        - [4]: "17:00","17:30","18:00","18:30"
      chosen[1]: "13:30"
      off[6]: "10:00","10:30","14:00","14:30","16:30","17:00"
    - kind: card
      title: 担当 佐藤さん
      text: ショートとカラーが得意です
      note: 線で消した時間は満席
      action: 変える
    - kind: pairs
      items[4]{label,value,look}:
        カットとカラー,"11,000円",
        指名料,550円,
        所要時間,2時間,muted
        合計,"11,550円",total
    - kind: buttons
      items[1]{label,tone,mark}:
        確認へ進む,accent,cursor
~~~

A clinic appointment screen with department tabs, a month calendar of open days and time slots:

~~~toon
ui-mock:
  title: 病院の診察予約
  chrome: phone
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 診察の予約
      actions[1]: ？
    - kind: tabs
      selected: 1
      items[4]: 内科,小児科,皮膚科,眼科
    - kind: cells
      header: true
      rows[6]:
        - [7]: 月,火,水,木,金,土,日
        - [7]: "","","","",1,2,3
        - [7]: 4,5,6,7,8,9,10
        - [7]: 11,12,13,14,15,16,17
        - [7]: 18,19,20,21,22,23,24
        - [7]: 25,26,27,28,29,30,31
      chosen[1]: "16"
      off[11]: "1","2","3","7","10","11","17","20","24","28","31"
      tones[5]{cell,tone}:
        "6",warning
        "9",warning
        "14",warning
        "23",warning
        "30",warning
    - kind: text
      text: 2027年1月・線で消した日は満員、色の付いた日は残りわずか
      look: muted
    - kind: cells
      look: keys
      rows[1]:
        - [4]: "9:00","9:30","10:30","11:00"
      chosen[1]: "9:30"
      off[1]: "11:00"
    - kind: field
      label: 診察券番号
      text: "000-0000"
      note: 初めての方は空欄のままで
    - kind: select
      text: 受診する方
      items[1]: 本人
    - kind: toast
      icon: ℹ
      tone: info
      text: 予約の10分前までに受付へお越しください
    - kind: buttons
      items[2]{label,tone,mark}:
        予約する,accent,cursor
        戻る,neutral,
~~~

A digital patient card with a barcode, a large queue number and how many are waiting ahead:

~~~toon
ui-mock:
  title: デジタル診察券
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: 診察券
      actions[1]: 🔔
    - kind: card
      title: こもれびクリニック
      text: 診察券番号 000-0000・山田 太郎 様
      note: 内科
      tone: info
    - kind: barcode
      text: 受付機にかざしてください（見本）
    - kind: text
      text: 42番
      look: display
    - kind: stats
      items[3]{label,value}:
        診察中,38番
        あと,4人
        目安,約20分
    - kind: progress
      text: 順番まで
      value: 70
    - kind: rows
      items[3]{text,icon,note}:
        次の予約,📅,"1/30 9:30"
        会計の履歴,🧾,3件
        問診票を書く,✎,未記入
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        診察券,🪪
        予約,📅
        順番,⏳
        設定,⚙
~~~

A medication record book listing dispensed items by date with a daily taken-or-not checklist:

~~~toon
ui-mock:
  title: おくすり手帳
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: おくすり手帳
      actions[2]: 🔍,⋯
    - kind: tabs
      selected: 1
      items[3]: 記録,きょう,薬局
    - kind: divider
      text: 2027年1月9日・こもれび薬局
    - kind: card
      title: ミカリン錠（架空）
      text: 14日分
      note: 内科
    - kind: card
      title: ソラミント点眼液（架空）
      text: 1本
      note: 眼科
    - kind: checklist
      items[3]{text,checked}:
        朝の分を記録,true
        昼の分を記録,true
        夜の分を記録,false
    - kind: accordion
      items[2]{text,open}:
        薬局からのお知らせ,false
        アレルギーの記録,false
    - kind: fab
      icon: ▣
      label: 読み取る
      tone: accent
~~~

A parking availability screen with numbered bays struck out when taken, fill bars per floor and nearby lots:

~~~toon
ui-mock:
  title: 駐車場の空き状況
  chrome: phone
  theme: dark
  parts[9]:
    - kind: input
      leading: 🔍
      text: みなと駅の近く
      trailing: ◎
    - kind: segments
      selected: 2
      items[3]: 1階,2階,屋上
    - kind: cells
      rows[3]:
        - [12]: 1,2,3,4,5,6,7,8,9,10,♿11,♿12
        - [12]: "","","","","","","","","","","",""
        - [12]: 13,14,15,16,17,18,19,20,21,22,23,24
      off[15]: "1","2","4","7","8","9","13","16","17","18","20","21","22","24","♿12"
      tones[2]{cell,tone}:
        ♿11,info
        ♿12,info
    - kind: text
      text: 2階 A列（入口側）・線で消したマスは駐車中、♿ は優先
      look: muted
    - kind: bars
      items[3]{label,value,note,tone}:
        1階,97,空き 2,danger
        2階,73,空き 16,warning
        屋上,53,空き 30,success
    - kind: stats
      items[3]{label,value}:
        空き,"48"
        満車率,74%
        30分,220円
    - kind: rows
      items[3]{text,icon,note}:
        みなと駅前パーキング,Ｐ,空き 48
        市民ホール駐車場,Ｐ,空き 3
        海岸通りパーキング,Ｐ,満車
    - kind: toggle
      text: 空きのある所だけ
      on: true
    - kind: nav
      selected: 1
      items[3]{label,icon}:
        地図,⌖
        一覧,☰
        履歴,◷
~~~

A charging-station kiosk showing connector choice, a large charge level, power over time and elapsed time:

~~~toon
ui-mock:
  title: EV充電スタンド
  chrome: panel
  window_title: ⚡ 充電器 3 番（見本）
  theme: dark
  parts[8]:
    - kind: radio
      selected: 1
      items[2]: 急速 50kW,普通 6kW
    - kind: text
      text: 64%
      look: display
    - kind: progress
      text: 充電中
      value: 64
    - kind: stats
      items[4]{label,value}:
        出力,48 kW
        経過,18分
        充電量,14.2 kWh
        料金,781円
    - kind: image
      lines[2]:
        - [6]: 0,60,0,0,180,0
        - [12]: 0,5,12,40,30,50,120,50,150,49,180,48
      dots[1]:
        - [3]: 180,48,3
      labels[4]{x,y,text}:
        6,-8,0分
        90,-8,9分
        172,-8,18分
        160,38,48 kW
      text: 出力の推移（kW）
    - kind: slider
      text: ここまで充電する
      value: 80
    - kind: toast
      icon: ⏳
      tone: info
      text: 80% まで あと約9分
    - kind: buttons
      items[1]{label,tone,mark}:
        ■ 充電を止める,danger,cursor
~~~

A station ticket machine with ticket-type tabs, a grid of fare keys, the count and the amount due:

~~~toon
ui-mock:
  title: 駅の券売機
  chrome: panel
  window_title: きっぷうりば 2番（見本）
  theme: dark
  parts[8]:
    - kind: text
      text: きっぷをお選びください
      look: heading
    - kind: segments
      selected: 1
      items[4]: きっぷ,回数券,定期券,チャージ
    - kind: cells
      look: keys
      rows[2]:
        - [4]: 150,180,210,240
        - [4]: 280,320,360,410
      chosen[1]: "320"
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 1枚,2枚,3枚,4枚
      chosen[1]: 2枚
    - kind: toggle
      text: こども
      on: false
    - kind: pairs
      items[3]{label,value,look}:
        320円 × 2枚,640円,
        投入,"1,000円",
        おつり,360円,total
    - kind: select
      text: 🌐
      items[1]: 日本語
    - kind: buttons
      items[3]{label,tone,mark}:
        とりけし,danger,
        領収書,neutral,
        発券,success,cursor
~~~

An ATM withdrawal screen with the transaction steps, a large amount display and an on-screen number pad:

~~~toon
ui-mock:
  title: ATMの引き出し
  chrome: panel
  window_title: みかん銀行 ATM（見本）
  theme: light
  parts[8]:
    - kind: stepper
      selected: 3
      items[4]: カード,暗証番号,金額,受け取り
    - kind: text
      text: お引き出しの金額を入力してください
      look: heading
    - kind: text
      text: "30,000 円"
      look: display
    - kind: text
      text: 1回 50万円まで・手数料 0円
      look: muted
    - kind: cells
      look: keys
      rows[4]:
        - [4]: 7,8,9,万
        - [4]: 4,5,6,千
        - [4]: 1,2,3,円
        - [4]: 0,00,訂正,確認
      chosen[1]: 確認
      tones[2]{cell,tone}:
        訂正,warning
        確認,success
    - kind: chip
      text: 1万円
    - kind: chip
      text: 3万円
    - kind: buttons
      items[2]{label,tone,mark}:
        とりけし,danger,
        確認,success,cursor
~~~

A self-checkout screen with the scanned items, the running total and the payment method choice:

~~~toon
ui-mock:
  title: セルフレジ
  chrome: panel
  window_title: セルフレジ 4 番（見本）
  theme: light
  parts[8]:
    - kind: stepper
      selected: 1
      items[3]: 読み取り,支払い,レシート
    - kind: toast
      icon: ▣
      tone: info
      text: 商品のバーコードを読み取ってください
    - kind: table
      rows[5]:
        - [3]: 商品,数,金額
        - [3]: 食パン 6枚切り,"1",198円
        - [3]: 牛乳 1L,"2",476円
        - [3]: りんご,"3",384円
        - [3]: レジ袋 大,"1",5円
    - kind: pairs
      items[3]{label,value,look}:
        小計 7点,"1,063円",
        値引き,−30円,
        合計,"1,033円",total
    - kind: rows
      items[2]{text,icon,note}:
        バーコードのない商品,🍎,さがす
        マイバッグを使う,👜,
    - kind: radio
      items[4]: 現金,カード,電子マネー,コード払い
    - kind: field
      label: ポイントカード
      text: 読み取り済み
      note: 10 ポイントがつきます
    - kind: buttons
      items[3]{label,tone,mark}:
        店員を呼ぶ,warning,
        1点とりけし,neutral,
        お会計へ,accent,cursor
~~~

A government online application form with progress steps, a validation error and required documents:

~~~toon
ui-mock:
  title: 行政手続きのオンライン申請
  chrome: browser
  window_title: shinsei.example.com/tenkyo
  theme: light
  parts[9]:
    - kind: breadcrumb
      items[3]: 手続き一覧,引っ越し,転入の届出
    - kind: stepper
      selected: 2
      items[4]: 本人確認,入力,書類,送信
    - kind: progress
      text: 入力の進み具合
      value: 50
    - kind: field
      label: 新しい住所（必須）
      text: みなと市みどり町 0-0-0
    - kind: field
      label: 引っ越した日（必須）
      text: 2027/13/01
      note: 日付を正しく入力してください
      invalid: true
    - kind: select
      text: 世帯
      items[2]: 世帯主,2人
    - kind: checklist
      items[3]{text,checked}:
        本人確認書類の写真,true
        転出証明書,false
        委任状（代理のとき）,false
    - kind: toast
      icon: 💾
      tone: success
      text: 入力内容を一時保存しました
    - kind: buttons
      items[3]{label,tone,mark}:
        戻る,neutral,
        一時保存,neutral,
        次へ,accent,cursor
~~~

A library account screen with borrowed books and bars for the loan period used, reservations and a renewal notice:

~~~toon
ui-mock:
  title: 図書館の貸出状況
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: みなと市立図書館
      actions[2]: 🔍,▣
    - kind: tabs
      selected: 1
      items[3]: 借りている,予約,履歴
    - kind: stats
      items[3]{label,value}:
        貸出中,3 / 10
        予約,"2"
        延滞,"0"
    - kind: bars
      items[3]{label,value,note,tone}:
        📕 星をめぐる旅,86,1/18 まで・あと2日,danger
        📗 はじめての天体観測,36,1/25 まで・あと9日,success
        📘 海辺の料理帖,36,1/25 まで・あと9日,success
    - kind: card
      title: 予約の本が届きました
      text: 月夜の図鑑・中央館カウンター
      note: 1/23 まで取り置き
      action: 場所を見る
      tone: success
    - kind: buttons
      items[2]{label,tone,mark}:
        まとめて延長,accent,cursor
        貸出カード,neutral,
    - kind: nav
      selected: 2
      items[4]{label,icon}:
        さがす,🔍
        マイ本棚,📚
        お知らせ,🔔
        設定,⚙
~~~

A disaster alert screen with a warning banner, the affected area, the rain outlook, shelters and a notification switch:

~~~toon
ui-mock:
  title: 防災速報
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "5:12"
      icons[3]: 🔔,📶,🔋
    - kind: toast
      icon: ⚠
      tone: danger
      text: 大雨警報・みなと市（5時10分発表）
    - kind: card
      title: 警戒レベル 3
      text: 高齢の方などは避難を始めてください
      note: これは訓練用の見本です
      tone: warning
    - kind: canvas
      text: いまの雨（░ 弱い ▒ 強い ▓ 非常に強い）
      lines[5]:
        - "┌──────────────────────────┐"
        - "│ ░░░▒▒▒▓▓▓▒▒░░            │"
        - "│  ░░▒▒▓▓▓◉▓▒▒░░   みなと市 │"
        - "│    ░░▒▒▒▒▒░░░            │"
        - "└──────────────────────────┘"
    - kind: bars
      items[3]{label,value,note,tone}:
        いま,53,42 mm,warning
        1時間後,69,55 mm,danger
        3時間後,15,12 mm,info
    - kind: rows
      items[3]{text,icon,note}:
        みどり小学校,🏫,400m・開設
        市民ホール,🏛,1.2km・開設
        海岸公園,🌳,使えません
    - kind: toggle
      text: この地域の通知
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        避難所への道,accent,cursor
        家族に知らせる,neutral,
~~~

A parcel locker kiosk where a code is entered on a keypad and the opened box is highlighted on the locker grid:

~~~toon
ui-mock:
  title: 宅配ロッカーの受け取り
  chrome: panel
  window_title: 📦 みどり町ロッカー（見本）
  theme: light
  parts[6]:
    - kind: stepper
      selected: 2
      items[3]: 番号入力,とびらが開く,受け取り
    - kind: columns
      items[2]:
        - title: とびら
          wide: true
          parts[2]:
            - kind: cells
              look: grid
              rows[3]:
                - [5]: 01,04,07,10,13
                - [5]: 02,05,08,11,14
                - [5]: 03,06,09,12,15
              chosen[1]: "07"
              tones[2]{cell,tone}:
                "07",success
                "11",info
            - kind: text
              text: 太い枠の 07 番が開きました。11 番にも荷物があります
              look: muted
        - title: 受け取り番号（6けた）
          parts[2]:
            - kind: text
              text: ●●●●●●
              look: display
            - kind: cells
              look: keys
              rows[4]:
                - [3]: 1,2,3
                - [3]: 4,5,6
                - [3]: 7,8,9
                - [3]: 消す,0,決定
    - kind: toast
      icon: ✓
      tone: success
      text: 荷物を取り出して、とびらを閉めてください
    - kind: text
      text: 保管期限 1月19日 まで・残り 1 個
      look: muted
    - kind: text
      text: 番号は通知メールに書かれています
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        もう1個受け取る,accent,cursor
        終わる,neutral,
~~~

A mobile event ticket with seat details, an entry code and a switch between tickets in the order:

~~~toon
ui-mock:
  title: イベントのチケット
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: マイチケット
      actions[1]: ⤴
    - kind: segments
      selected: 1
      items[2]: 1枚目,2枚目
    - kind: image
      art: 🎪
      text: 星空フェスティバル 2027
    - kind: pairs
      items[3]{label,value,look}:
        日時,"2/11 開場 16:00 開演 17:00",
        会場,みなと市民ホール,
        座席,1階 C列 14番,total
    - kind: barcode
      look: qr
      text: 入場口でこの画面を見せてください（見本）
    - kind: toast
      icon: ℹ
      tone: info
      text: 画面の写しでは入場できません
    - kind: pagination
      count: 2
      selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        同行者に渡す,accent,cursor
        会場への道,neutral,
~~~

A car rental booking page with pickup details, a gallery of car classes, options and the price breakdown:

~~~toon
ui-mock:
  title: レンタカーの車種選び
  chrome: browser
  window_title: rentacar.example.com/cars
  theme: light
  parts[7]:
    - kind: breadcrumb
      items[3]: 日時と店舗,車種,オプション
    - kind: select
      text: 出発
      items[3]: みなと駅前店,"1/16 10:00","1/17 18:00"
    - kind: chip
      text: 🚭 禁煙
    - kind: chip
      text: 👥 5人まで
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        軽,"5,500円から",🚗,neutral
        コンパクト,"7,150円から",🚙,accent
        ミニバン,"13,200円から",🚐,neutral
    - kind: checklist
      items[3]{text,checked}:
        "免責補償 1,100円",true
        "チャイルドシート 550円",false
        "ETCカード 330円",true
    - kind: pairs
      items[3]{label,value,look}:
        コンパクト 2日,"14,300円",
        オプション,"1,430円",
        合計,"15,730円",total
~~~

A confirmation dialog for a bulky-waste pickup request listing the items, the fee total and the collection day:

~~~toon
ui-mock:
  title: 粗大ごみの申込確認
  chrome: dialog
  window_title: 申込内容の確認
  theme: light
  parts[6]:
    - kind: table
      rows[4]:
        - [3]: 品目,数,手数料
        - [3]: いす,"2",400円
        - [3]: 本棚（高さ180cmまで）,"1",800円
        - [3]: 電子レンジ,"1",400円
    - kind: pairs
      items[3]{label,value,look}:
        収集日,1/21 水,
        受付番号,"0000",
        合計 4点,"1,600円",total
    - kind: field
      label: 出す場所
      text: 玄関先（道路に面した所）
    - kind: toast
      icon: 🏷
      tone: info
      text: 処理券を買い、受付番号を書いて貼ってください
    - kind: checklist
      items[2]{text,checked}:
        朝8時までに出します,true
        立ち会いは不要です,true
    - kind: buttons
      items[2]{label,tone,mark}:
        直す,neutral,
        この内容で申し込む,accent,cursor
~~~

A bus-stop arrival board with a large countdown, the next buses and how many stops away the nearest one is:

~~~toon
ui-mock:
  title: バスの接近表示
  chrome: tv
  theme: dark
  parts[7]:
    - kind: text
      text: 🚏 みどり町二丁目・のりば 2
      look: heading
    - kind: text
      text: まもなく
      look: display
    - kind: table
      rows[4]:
        - [4]: 系統,行き先,時刻,あと
        - [4]: "12",みなと駅,"10:24",まもなく
        - [4]: "21",市民ホール,"10:31",約7分
        - [4]: "12",みなと駅,"10:44",約20分
    - kind: cells
      rows[3]:
        - [4]: 3つ前,2つ前,1つ前,ここ
        - [4]: 海岸通り,みどり小前,みどり町1丁目,二丁目
        - [4]: "","",🚌,📍
      chosen[1]: r3c3
      tones[1]{cell,tone}:
        r3c3,info
    - kind: toast
      icon: 🚌
      tone: success
      text: まもなく 12 系統 みなと駅ゆきが まいります
    - kind: toast
      icon: ⚠
      tone: warning
      text: 21 系統は 道路の混雑で 約5分 おくれています
    - kind: text
      text: "10:23 現在・♿ は低床のバスです"
      look: muted
~~~

### Work and development (23)

A team board with three columns of cards and a work-in-progress limit:

~~~toon
ui-mock:
  title: カンバンボード
  chrome: window
  window_title: 開発ボード
  theme: light
  parts[6]:
    - kind: segments
      selected: 1
      items[3]: ボード,一覧,バックログ
    - kind: chip
      text: 👤 自分の担当
    - kind: chip
      text: 🏷 不具合
    - kind: columns
      items[3]:
        - title: 未着手 4
          parts[3]:
            - kind: card
              title: 検索の絞込
              note: 🏷 改善
            - kind: card
              title: 印刷の崩れ
              note: 🏷 不具合
              tone: danger
            - kind: card
              title: 月次の集計
              note: 🏷 改善
        - title: 進行中 2 / 3
          parts[3]:
            - kind: card
              title: 通知の文面
              note: 👤 佐藤
              tone: info
            - kind: card
              title: 保存の遅さ
              text: ⚠ 3日動いていません
              note: 👤 田中
              tone: warning
            - kind: text
              text: あと1枚まで
              look: muted
        - title: 完了 5
          parts[2]:
            - kind: checklist
              items[3]{text,checked}:
                画面の余白,true
                初期設定,true
                色の統一,true
            - kind: text
              text: ほか2枚
              look: muted
    - kind: toast
      icon: ⚠
      tone: warning
      text: 「保存の遅さ」が3日動いていません
    - kind: fab
      icon: ＋
      label: カード
      tone: accent
~~~

An issue ticket with the discussion, a task list and the comment box beside a details sidebar:

~~~toon
ui-mock:
  title: 課題票の詳細
  chrome: browser
  window_title: tracker.example.com/issues/128
  theme: light
  parts[3]:
    - kind: breadcrumb
      items[3]: 開発,課題,"#128"
    - kind: text
      text: 印刷すると表の右端が切れる
      look: heading
    - kind: columns
      items[2]:
        - wide: true
          parts[4]:
            - kind: bubble
              text: A4縦で5列目が欠けます。横向きなら入ります。
              side: left
              reaction: 👀
            - kind: checklist
              items[3]{text,checked}:
                再現する手順を書く,true
                列幅の計算を直す,false
                印刷の確認を足す,false
            - kind: input
              leading: 💬
              text: コメントを書く
            - kind: buttons
              items[2]{label,tone,mark}:
                コメントする,accent,cursor
                閉じる,neutral,
        - title: 詳細
          parts[4]:
            - kind: chip
              text: 🟢 オープン
            - kind: chip
              text: 🏷 不具合
            - kind: chip
              text: 👤 田中
            - kind: pairs
              items[3]{label,value}:
                優先度,高
                期限,12/25
                関連,"#131"
~~~

A code review with the changed lines, a line comment and the verdict choice:

~~~toon
ui-mock:
  title: プルリクエストのレビュー
  chrome: browser
  window_title: code.example.com/pulls/42
  theme: light
  parts[8]:
    - kind: text
      text: "列幅の合計を用紙幅に収める #42"
      look: heading
    - kind: tabs
      selected: 3
      items[4]: 会話,コミット,変更 2,チェック
    - kind: canvas
      text: print_layout.py
      tone: info
      lines[6]:
        - " 12   def fit(cols, page):"
        - " 13 -     return cols"
        - " 13 +     total = sum(cols)"
        - " 14 +     if total <= page:"
        - " 15 +         return cols"
        - " 16 +     return scale(cols, page / total)"
    - kind: bubble
      text: 0列のときは total が 0 になりませんか？
      side: left
      reaction: 👍
    - kind: stats
      items[3]{label,value}:
        追加,"+18"
        削除,"-3"
        ファイル,"2"
    - kind: radio
      selected: 2
      items[3]: コメントだけ,承認する,修正を求める
    - kind: field
      label: まとめ
      text: 0列の扱いだけ確認してください
    - kind: buttons
      items[1]{label,tone,mark}:
        レビューを送る,success,cursor
~~~

A pipeline run with its stages, the job table and the failed job's log folded open:

~~~toon
ui-mock:
  title: CIの実行結果
  chrome: browser
  window_title: ci.example.com/runs/3051
  theme: dark
  parts[7]:
    - kind: text
      text: "実行 #3051 · main · 4分12秒"
      look: muted
    - kind: stepper
      selected: 3
      items[4]: 取得,ビルド,テスト,配備
    - kind: timeline
      items[4]{time,text,note,state}:
        18秒,lint,✅ 合格,done
        1分40秒,build,✅ 合格,done
        2分02秒,test (3.13),❌ 2件が失敗,now
        —,deploy,⏸ 待ち,todo
    - kind: accordion
      items[2]{text,open}:
        test (3.13) のログ,true
        成果物 2件,false
    - kind: progress
      text: テスト 212 / 214 合格
      value: 99
    - kind: toast
      icon: ✕
      tone: danger
      text: 2件のテストが失敗しました
    - kind: buttons
      items[2]{label,tone,mark}:
        失敗だけ再実行,accent,cursor
        全部やり直す,neutral,
~~~

An editor with a file tree, file tabs, numbered code, a problem notice and the status line:

~~~toon
ui-mock:
  title: コードエディタ
  chrome: window
  window_title: print_layout.py — 帳票
  theme: dark
  parts[2]:
    - kind: columns
      items[2]:
        - title: 📁 帳票
          parts[1]:
            - kind: menu
              selected: 2
              items[5]: layout/,print_layout.py,test_layout.py,README.md,pyproject.toml
        - wide: true
          parts[5]:
            - kind: tabs
              selected: 1
              items[3]: print_layout.py,test_layout.py,README.md
            - kind: breadcrumb
              items[3]: 帳票,layout,fit
            - kind: canvas
              lines[8]:
                - " 10 │ def fit(cols, page):"
                - " 11 │     total = sum(cols)"
                - " 12 │     if total <= page:"
                - " 13 │         return cols"
                - " 14 │     ratio = page / total"
                - " 15 │     return [c * ratio for c in cols]"
                - " 16 │"
                - " 17 │ def render(table):▌"
            - kind: menu
              selected: 2
              items[4]: render,render_page,render_row,reversed
            - kind: toast
              icon: ⚠
              tone: warning
              text: 17行目 関数の本体がありません
    - kind: text
      text: ⎇ fix/print-width · UTF-8 · 行17 列19 · ⚠1
      look: muted
~~~

A shell session with a command, its output and the waiting prompt:

~~~toon
ui-mock:
  title: ターミナル
  chrome: window
  window_title: "~/work/report — zsh"
  theme: dark
  parts[4]:
    - kind: tabs
      selected: 1
      items[2]: zsh,サーバー
    - kind: canvas
      lines[8]:
        - "$ git status -sb"
        - "## fix/print-width"
        - " M print_layout.py"
        - "?? tests/test_layout.py"
        - "$ python -m pytest -q"
        - "......                          [100%]"
        - "6 passed in 0.42s"
        - "$ ▌"
    - kind: chip
      text: ↑ 履歴
    - kind: chip
      text: ⌃C 中断
~~~

A log viewer with a search box, level filters and the matching lines:

~~~toon
ui-mock:
  title: ログビューア
  chrome: window
  window_title: ログ — 帳票サーバー
  theme: dark
  parts[8]:
    - kind: input
      leading: 🔍
      text: timeout
      trailing: ⏎
    - kind: select
      text: 期間
      items[2]: 直近1時間,すべての機器
    - kind: chip
      text: 🔴 ERROR 2
    - kind: chip
      text: 🟡 WARN 5
    - kind: chip
      text: ⚪ INFO 318
    - kind: canvas
      lines[6]:
        - "10:02:11 INFO  起動しました port=8080"
        - "10:04:37 WARN  応答が遅い 1.8s /print"
        - "10:04:52 ERROR timeout 5.0s /print"
        - "10:04:52 INFO  再試行 1/3"
        - "10:05:03 ERROR timeout 5.0s /print"
        - "10:05:20 INFO  復旧しました"
    - kind: toggle
      text: 新しい行を追いかける
      on: true
    - kind: pagination
      count: 5
      selected: 5
~~~

An on-call phone screen with the counts, firing alerts and a mute switch:

~~~toon
ui-mock:
  title: 監視アラートの一覧
  chrome: phone
  window_title: アラート
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "03:14"
      icons[3]: 🔔,📶,🔋
    - kind: appbar
      leading: ☰
      title: アラート
      actions[2]: 🔍,⚙
    - kind: stats
      items[3]{label,value}:
        発生中,"2"
        確認済み,"1"
        復旧,"7"
    - kind: card
      title: 🔴 帳票サーバー 応答なし
      text: 3分間 応答が返っていません
      note: "03:11 から"
      action: 確認する
      tone: danger
    - kind: card
      title: 🟡 ディスク残り 12%
      text: 保管庫1 の空きが減っています
      note: "02:40 から"
      action: 確認する
      tone: warning
    - kind: canvas
      text: 応答時間（直近30分）
      lines[4]:
        - "5s┤                  ▂▆██"
        - "  ┤            ▁▂▃▅▇████"
        - "1s┤▁▁▂▁▁▂▂▁▂▃▄▅█████████"
        - "  └─────────┬─────────┬─"
    - kind: toggle
      text: 1時間だけ通知を止める
      on: false
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        発生中,🔔
        履歴,◷
        当番,👤
        設定,⚙
~~~

A request builder with the method, the address and parameters beside the returned JSON:

~~~toon
ui-mock:
  title: APIコンソール
  chrome: browser
  window_title: api.example.com/console
  theme: light
  parts[1]:
    - kind: columns
      items[2]:
        - title: 要求
          wide: true
          parts[5]:
            - kind: select
              text: メソッド
              items[2]: GET,v2
            - kind: field
              label: パス
              text: /orders?status=open&limit=2
            - kind: tabs
              selected: 1
              items[3]: パラメータ,ヘッダー,本文
            - kind: table
              rows[3]:
                - [2]: 名前,値
                - [2]: status,open
                - [2]: limit,"2"
            - kind: buttons
              items[2]{label,tone,mark}:
                送る,accent,cursor
                curl を写す,neutral,
        - title: 応答
          wide: true
          parts[3]:
            - kind: chip
              text: 🟢 200 OK
            - kind: chip
              text: ⏱ 84ms
            - kind: canvas
              text: 応答の本文
              lines[7]:
                - "{"
                - "  \"total\": 2,"
                - "  \"orders\": ["
                - "    {\"id\": 1001, \"status\": \"open\"},"
                - "    {\"id\": 1002, \"status\": \"open\"}"
                - "  ]"
                - "}"
~~~

A table browser with the path, a list of tables, a query line, the rows and the pages:

~~~toon
ui-mock:
  title: データベースのテーブル閲覧
  chrome: window
  window_title: 帳票DB — orders
  theme: light
  parts[3]:
    - kind: breadcrumb
      items[3]: 帳票DB,public,orders
    - kind: columns
      items[2]:
        - title: 🗄 テーブル
          parts[1]:
            - kind: menu
              selected: 2
              items[4]: customers,orders,order_items,payments
        - wide: true
          parts[5]:
            - kind: tabs
              selected: 1
              items[3]: データ,列の定義,索引
            - kind: input
              leading: ⌕
              text: "WHERE status = 'open'"
              trailing: ▶
            - kind: table
              rows[5]:
                - [4]: id 🔑,customer,total,status
                - [4]: "1001",みかん商店,"12,800",open
                - [4]: "1002",あおば文具,"3,300",open
                - [4]: "1005",こだま印刷,"48,000",open
                - [4]: "1009",ひなた堂,"960",open
            - kind: text
              text: 4行 / 全 1,204行 · 12ms
              look: muted
            - kind: pagination
              count: 6
              selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 行を足す,neutral,
        CSVで出す,neutral,
~~~

An admin list of accounts with a search, a status filter and row actions:

~~~toon
ui-mock:
  title: 管理画面のユーザー一覧
  chrome: browser
  window_title: admin.example.com/users
  theme: light
  parts[8]:
    - kind: text
      text: ユーザー 24人
      look: heading
    - kind: input
      leading: 🔍
      text: 名前かメールで探す
      trailing: ⏎
    - kind: segments
      selected: 1
      items[4]: すべて,有効,招待中,停止
    - kind: table
      rows[5]:
        - [4]: 名前,役割,状態,""
        - [4]: 田中 a@example.com,管理者,🟢 有効,⋯
        - [4]: 鈴木 b@example.com,編集者,🟢 有効,⋯
        - [4]: 佐藤 c@example.com,閲覧者,✉ 招待中,⋯
        - [4]: 高橋 d@example.com,編集者,⏸ 停止,⋯
    - kind: menu
      items[4]: 役割を変える,招待を送り直す,停止する,削除する
    - kind: pagination
      count: 3
      selected: 1
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 招待する,accent,cursor
        CSVで出す,neutral,
    - kind: toast
      icon: ✓
      tone: success
      text: 佐藤さんに招待を送りました
~~~

A dialog that picks a role and turns its permissions on and off:

~~~toon
ui-mock:
  title: 権限設定
  chrome: dialog
  window_title: 鈴木さんの権限
  theme: light
  parts[8]:
    - kind: select
      text: 役割
      items[1]: 編集者
    - kind: cells
      look: grid
      header: true
      rows[4]:
        - [4]: 対象,見る,書く,消す
        - [4]: 帳票,✅,✅,—
        - [4]: 顧客,✅,✅,—
        - [4]: 請求,—,—,—
      chosen[1]: r3c3
      tones[1]{cell,tone}:
        ✅,success
    - kind: divider
      text: 個別に足す（太い枠）
    - kind: toggle
      text: 顧客を書き換える
      on: true
    - kind: toggle
      text: 請求を見る
      on: false
    - kind: field
      label: 期限
      text: 2027-03-31
      note: 過ぎると役割の既定に戻ります
    - kind: toast
      icon: ⚠
      tone: warning
      text: 役割より広い権限が1つあります
    - kind: buttons
      items[2]{label,tone,mark}:
        取り消す,neutral,
        保存する,accent,cursor
~~~

A time clock on the phone with the big clock, the punch buttons and today's record as a timeline:

~~~toon
ui-mock:
  title: 勤怠の打刻
  chrome: phone
  window_title: 打刻
  theme: light
  parts[9]:
    - kind: statusbar
      time: "18:32"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      title: 打刻
      avatar: 田
    - kind: text
      text: 12月28日（月）
      look: muted
    - kind: text
      text: "18:32"
      look: display
    - kind: segments
      selected: 1
      items[3]: 出社,在宅,外出
    - kind: buttons
      items[3]{label,tone,mark}:
        出勤,neutral,
        休憩,neutral,
        退勤,accent,cursor
    - kind: timeline
      items[4]{time,text,note,state}:
        "09:01",出勤,出社,done
        "12:00",休憩に入る,,done
        "13:00",休憩から戻る,いま仕事中,now
        —,退勤,まだ押していません,todo
    - kind: stats
      items[3]{label,value}:
        今日,"8:31"
        今月の残業,"6:20"
        有休 残り,"11日"
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        打刻,◷
        月の一覧,▦
        申請,✎
        設定,⚙
~~~

An expense claim form with its steps, the receipt, the amount and a validation error:

~~~toon
ui-mock:
  title: 経費精算の申請
  chrome: phone
  window_title: 経費の申請
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 経費の申請
      actions[1]: ⋯
    - kind: stepper
      selected: 1
      items[4]: 入力,確認,承認,振込
    - kind: image
      art: 🧾
      text: 領収書_1228.jpg
    - kind: select
      text: 科目
      items[1]: 交通費
    - kind: field
      label: 金額
      text: "1,480 円"
    - kind: field
      label: 利用日
      text: ""
      note: 利用日を入れてください
      invalid: true
    - kind: field
      label: 用途
      text: 客先との打ち合わせ（往復）
    - kind: toggle
      text: 立て替え払い
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        下書きに保存,neutral,
        確認へ進む,accent,cursor
~~~

An approver's inbox of claims with the amounts and approve or send-back actions:

~~~toon
ui-mock:
  title: 経費の承認待ち
  chrome: browser
  window_title: keihi.example.com/approvals
  theme: light
  parts[8]:
    - kind: tabs
      selected: 1
      items[3]: 承認待ち 3,差し戻し 1,済み
    - kind: card
      title: 鈴木 · 交通費ほか 3件
      text: "4,540円 · 客先との打ち合わせ"
      note: 12/26 申請
      action: 開く
      tone: info
    - kind: card
      title: 佐藤 · 宿泊費
      text: "18,000円 · 上限 15,000円を超えています"
      note: 12/25 申請
      action: 開く
      tone: warning
    - kind: checklist
      items[3]{text,checked}:
        "鈴木 · 4,540円",true
        "佐藤 · 18,000円",false
        "伊藤 · 3,300円",true
    - kind: pairs
      items[3]{label,value,look}:
        鈴木 交通費ほか,"4,540円",
        伊藤 書籍,"3,300円",
        選んだ 2件の合計,"7,840円",total
    - kind: field
      label: コメント
      text: ""
      note: 差し戻すときは理由が要ります
    - kind: buttons
      items[2]{label,tone,mark}:
        差し戻す,neutral,
        承認する,success,cursor
    - kind: toast
      icon: ✓
      tone: success
      text: 高橋さんの申請を承認しました
~~~

A CRM account page with the stage, key numbers, the activity list and next actions:

~~~toon
ui-mock:
  title: 顧客管理の顧客詳細
  chrome: browser
  window_title: crm.example.com/accounts/37
  theme: light
  parts[8]:
    - kind: breadcrumb
      items[3]: 顧客,関東,みかん商店
    - kind: card
      title: みかん商店
      text: 小売 · 従業員 40人 · 担当 田中
      note: info@example.com · 000-0000-0000
      action: 編集
    - kind: stepper
      selected: 3
      items[5]: 見込み,提案,見積,契約,継続
    - kind: stats
      items[3]{label,value}:
        見積額,"48万"
        確度,"60%"
        次回,"1/8"
    - kind: tabs
      selected: 1
      items[3]: 活動,案件,連絡先
    - kind: timeline
      items[4]{time,text,note,state}:
        12/10,問い合わせを受けた,☎ 電話,done
        12/18,訪問して要件を聞いた,👣 山田店長,done
        12/24,見積書を送った,✉ 返事待ち,now
        1/8,次回の打ち合わせ,契約の条件,todo
    - kind: input
      leading: ✎
      text: メモを足す
    - kind: buttons
      items[2]{label,tone,mark}:
        予定を入れる,accent,cursor
        電話を記録,neutral,
~~~

A stock list with a warehouse choice, low-stock filter, quantities and a reorder warning:

~~~toon
ui-mock:
  title: 在庫管理の一覧
  chrome: window
  window_title: 在庫 — 第1倉庫
  theme: light
  parts[8]:
    - kind: select
      text: 倉庫
      items[2]: 第1倉庫,すべての分類
    - kind: input
      leading: ▥
      text: 品番を読み取る・探す
      trailing: 📷
    - kind: radio
      selected: 2
      items[3]: すべて,少ないものだけ,切れたもの
    - kind: table
      rows[5]:
        - [4]: 品番,品名,在庫,発注点
        - [4]: A-101,コピー用紙 A4,"8",20 ⚠
        - [4]: A-204,トナー 黒,"2",5 ⚠
        - [4]: B-017,封筒 長3,"0",10 ✕
        - [4]: C-330,付箋,"64","30"
    - kind: bars
      items[4]{label,value,note,tone}:
        コピー用紙 A4,40,発注点の 40%,warning
        トナー 黒,40,発注点の 40%,warning
        封筒 長3,0,切れ,danger
        付箋,100,発注点の 2倍,success
    - kind: toast
      icon: ⚠
      tone: warning
      text: 3品が発注点を下回っています
    - kind: buttons
      items[3]{label,tone,mark}:
        入庫,neutral,
        出庫,neutral,
        まとめて発注,accent,cursor
    - kind: pagination
      count: 4
      selected: 1
~~~

A meeting window with the participant tiles, a chat panel and the call controls:

~~~toon
ui-mock:
  title: ビデオ会議
  chrome: window
  window_title: 週次の定例 · 00:24:10
  theme: dark
  parts[4]:
    - kind: chip
      text: 🔴 録画中
    - kind: chip
      text: 👥 4人
    - kind: columns
      items[2]:
        - wide: true
          parts[1]:
            - kind: gallery
              columns: 2
              items[4]{title,note,art,tone}:
                田中,🎙 話し中,웃,success
                鈴木,🔇,웃,neutral
                佐藤,🖥 画面を共有,▤,info
                高橋,✋ 挙手,웃,warning
        - title: 💬 チャット
          parts[3]:
            - kind: bubble
              text: 資料の3枚目をもう一度見せてください
              side: left
              reaction: 👍
            - kind: bubble
              text: 共有し直します
              side: right
              tone: info
            - kind: input
              leading: 💬
              text: 全員にメッセージ
    - kind: cells
      look: keys
      rows[1]:
        - [5]: 🎙 ミュート,📷 カメラ,🖥 共有,✋ 挙手,📞 退出
      chosen[1]: 🎙 ミュート
      tones[1]{cell,tone}:
        📞 退出,danger
~~~

A scheduling poll with candidate slots, everyone's answers and your own choice:

~~~toon
ui-mock:
  title: 日程調整の候補投票
  chrome: browser
  window_title: chosei.example.com/p/kickoff
  theme: light
  parts[8]:
    - kind: text
      text: キックオフの日程
      look: heading
    - kind: text
      text: 1時間 · オンライン · 回答 3 / 4人
      look: muted
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [4]: 候補,田中,鈴木,佐藤
        - [4]: "1/6(水)10:00",○,△,○
        - [4]: "1/7(木)14:00",○,○,○
        - [4]: "1/8(金)16:00",×,○,△
        - [4]: "1/12(火)10:00",△,×,○
      chosen[1]: "1/7(木)14:00"
      tones[3]{cell,tone}:
        ○,success
        △,warning
        ×,danger
    - kind: toast
      icon: ★
      tone: success
      text: "いちばん合うのは 1/7 (木) 14:00"
    - kind: field
      label: 名前
      text: 高橋
    - kind: cells
      look: keys
      header: true
      rows[2]:
        - [4]: 1/6,1/7,1/8,1/12
        - [4]: △,○,×,○
      tones[3]{cell,tone}:
        ○,success
        △,warning
        ×,danger
    - kind: field
      label: ひとこと
      text: 金曜は15時以降なら可
    - kind: buttons
      items[1]{label,tone,mark}:
        回答する,accent,cursor
~~~

A spreadsheet with the formula bar, a cell grid with a selected cell and sheet tabs:

~~~toon
ui-mock:
  title: 表計算のシート
  chrome: window
  window_title: 12月の経費.sheet
  theme: light
  parts[7]:
    - kind: chip
      text: 𝐁
    - kind: chip
      text: ¥
    - kind: chip
      text: Σ
    - kind: input
      leading: fx
      text: "=SUM(C2:C4)"
      trailing: ✓
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [4]: "",A,B,C
        - [4]: 1,日付,科目,金額
        - [4]: 2,12/24,交通費,"1,480"
        - [4]: 3,12/25,会議費,"2,200"
        - [4]: 4,12/26,消耗品,860
        - [4]: 5,"",合計,"4,540"
      chosen[1]: r6c4
    - kind: text
      text: C5 を選択中 · 合計 4,540
      look: muted
    - kind: tabs
      selected: 1
      items[3]: 12月,11月,＋
~~~

A wiki article with the path, the page tree, folded sections and who last edited it:

~~~toon
ui-mock:
  title: 社内Wikiの記事
  chrome: browser
  window_title: wiki.example.com/dev/release
  theme: light
  parts[5]:
    - kind: input
      leading: 🔍
      text: Wikiを探す
    - kind: breadcrumb
      items[3]: 開発,手順,リリースの手順
    - kind: columns
      items[2]:
        - title: 📂 手順
          parts[1]:
            - kind: menu
              selected: 2
              items[4]: ビルドの手順,リリースの手順,障害対応の手順,配備の仕組み
        - wide: true
          parts[5]:
            - kind: text
              text: リリースの手順
              look: heading
            - kind: text
              text: 最終更新 12/22 田中 · 版 14 · 👁 86
              look: muted
            - kind: toast
              icon: ℹ
              tone: info
              text: 毎週木曜の15時に行います
            - kind: lines
              count: 3
            - kind: accordion
              items[3]{text,open}:
                1. 前日の準備,true
                2. 当日の流れ,false
                3. うまくいかないとき,false
    - kind: rows
      items[2]{text,icon,note}:
        配備の仕組み,📄,関連
        障害の連絡先,📄,関連
    - kind: buttons
      items[2]{label,tone,mark}:
        ✎ 編集,accent,
        履歴,neutral,
~~~

A team chat thread with the first message, its replies, reactions and the reply box:

~~~toon
ui-mock:
  title: チャットのスレッド
  chrome: phone
  window_title: スレッド
  theme: light
  parts[9]:
    - kind: appbar
      leading: ‹
      title: "スレッド #開発"
      actions[2]: 🔔,⋯
    - kind: bubble
      text: 木曜のリリース、帳票の修正も入れますか？
      side: left
      reaction: 👀
    - kind: divider
      text: 3件の返信
    - kind: bubble
      text: テストが通れば入れたいです
      side: left
    - kind: bubble
      text: 今 CI を回しています。10分ください
      side: right
      tone: info
    - kind: bubble
      text: 通りました ✅
      side: right
      tone: info
      reaction: 🎉
    - kind: toggle
      text: チャンネルにも投稿する
      on: false
    - kind: input
      leading: ＋
      text: 返信する
      trailing: ➤
    - kind: text
      text: 鈴木さんが入力中…
      look: muted
~~~

A project schedule with task bars on a five-week scale and overall progress:

~~~toon
ui-mock:
  title: ガントチャート
  chrome: window
  window_title: 帳票の入れ替え — 工程
  theme: light
  parts[8]:
    - kind: segments
      selected: 2
      items[3]: 日,週,月
    - kind: select
      text: 表示
      items[2]: 全員,遅れを強調
    - kind: bars
      items[5]{label,from,value,note,tone}:
        要件,0,13,12/7–12/11 済み,success
        設計,13,31,12/11–12/21 済み,success
        実装,44,34,12/21–1/1 進行中,accent
        試験,72,22,12/30–1/6,neutral
        移行,91,9,1/5–1/8 ◆,neutral
    - kind: text
      text: 左端が 12/7、右端が 1/8。今日 12/28 は実装の帯の途中です
      look: muted
    - kind: progress
      text: 全体の進み
      value: 55
    - kind: stats
      items[3]{label,value}:
        済み,"2"
        進行中,"1"
        遅れ,"0"
    - kind: toast
      icon: ◆
      tone: info
      text: 次の節目 1/8 移行の完了
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ 作業,accent,
        書き出す,neutral,
~~~

### Media, learning and community (22)

A news front page in a browser: category tabs, a lead story and headlines beside a ranking sidebar, and paging:

~~~toon
ui-mock:
  title: ニュースの一覧
  chrome: browser
  window_title: news.example.com/top
  theme: light
  parts[5]:
    - kind: tabs
      selected: 1
      items[5]: 主要,国内,経済,スポーツ,科学
    - kind: toast
      icon: ⚡
      tone: danger
      text: 速報　みかん市で初雪を観測
    - kind: columns
      items[2]:
        - title: 主要
          wide: true
          parts[2]:
            - kind: card
              title: 新しい市立図書館が来春オープン
              text: 蔵書は30万冊、屋上に読書テラスを設置
              note: 12分前・くらし
              action: 続きを読む
              tone: info
            - kind: rows
              items[4]{text,icon,note}:
                商店街で冬の灯りまつり始まる,🏮,1時間前
                路線バスが新ダイヤへ,🚌,2時間前
                地元チームが3連勝,⚽,3時間前
                流星群は今夜が見ごろ,🌠,5時間前
        - title: ランキング
          parts[2]:
            - kind: pairs
              items[3]{label,value}:
                1 流星群は今夜が見ごろ,"8,204"
                2 図書館が来春オープン,"6,518"
                3 バスが新ダイヤへ,"3,977"
            - kind: chip
              text: "# 冬のイベント"
    - kind: pagination
      count: 5
      selected: 1
    - kind: text
      text: 12月28日（月）9:40 更新
      look: muted
~~~

An e-book library: a continue-reading progress bar, shelf segments and a cover grid:

~~~toon
ui-mock:
  title: 電子書籍の本棚
  chrome: phone
  window_title: 本棚
  theme: light
  parts[8]:
    - kind: statusbar
      time: "22:14"
      icons[2]: 🛜,🔋
    - kind: appbar
      title: 本棚
      actions[2]: 🔍,⇅
    - kind: segments
      selected: 1
      items[3]: すべて,読みかけ,読了
    - kind: card
      title: 続きを読む　雨の日の喫茶店
      text: 第4章　窓ぎわの席
      note: 残り 約38分
      action: 開く
      tone: accent
    - kind: progress
      text: 雨の日の喫茶店
      value: 62
    - kind: gallery
      columns: 3
      items[6]{title,note,art,tone}:
        雨の日の喫茶店,62%,☕,accent
        星をよむ本,読了,✦,success
        はじめての園芸,18%,🌱,info
        猫と暮らす,未読,🐈,neutral
        山歩き入門,読了,⛰,success
        夜のレシピ,5%,🍲,info
    - kind: chip
      text: ⬇ 端末に保存 4冊
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        本棚,📚
        ストア,🛍
        検索,🔍
        設定,⚙
~~~

A podcast show page: cover, follow button, episode rows and a mini player at the bottom:

~~~toon
ui-mock:
  title: ポッドキャストの番組ページ
  chrome: phone
  window_title: 番組
  theme: dark
  parts[9]:
    - kind: appbar
      leading: ‹
      title: 番組
      actions[2]: ⤴,⋯
    - kind: image
      art: 🎙
      text: ゆるっと科学ラジオ
    - kind: text
      text: 毎週木曜 更新・全48話
      look: muted
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ フォロー,accent,cursor
        ▶ 最新話,neutral,
    - kind: rating
      value: 4
      text: 4.5（312件）
    - kind: rows
      items[3]{text,icon,note}:
        "#48 雪の結晶はなぜ六角形",▶,24分
        "#47 眠気と昼ごはん",▶,31分
        "#46 渡り鳥の地図",⬇,28分
    - kind: divider
      text: 再生中
    - kind: slider
      text: "#48　08:12 / 24:05"
      value: 34
    - kind: buttons
      items[3]{label,tone,mark}:
        ↺15,neutral,
        ⏸,accent,
        1.2倍,neutral,
~~~

A photo library: date-grouped thumbnail grids, an album switch and a selection toast:

~~~toon
ui-mock:
  title: 写真ギャラリー
  chrome: phone
  window_title: 写真
  theme: light
  parts[8]:
    - kind: appbar
      title: 写真
      actions[2]: 🔍,☑
    - kind: segments
      selected: 1
      items[3]: 日,月,年
    - kind: divider
      text: 12月27日・みなと公園
    - kind: gallery
      columns: 4
      items[8]{title,note,art,tone}:
        波,,🌊,neutral
        ヨット,,⛵,neutral
        かもめ,,🐦,neutral
        夕焼け,☆,🌅,accent
        おにぎり,,🍙,neutral
        散歩,,🐕,neutral
        動画,▶ 0:12,🎞,info
        月,,🌙,neutral
    - kind: divider
      text: 12月24日・自宅
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        ツリー,,🎄,neutral
        ケーキ,,🍰,neutral
        キャンドル,,🕯,neutral
        プレゼント,,🎁,neutral
    - kind: toast
      icon: ☁
      tone: info
      text: 12枚をバックアップしました
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        写真,🖼
        アルバム,▦
        思い出,✦
        検索,🔍
~~~

A camera viewfinder: a framing grid with a focus box, zoom chips, mode segments and the shutter row:

~~~toon
ui-mock:
  title: カメラの撮影画面
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ⚡
      title: 写真
      actions[3]: ◐,⏱,⚙
    - kind: image
      lines[7]:
        - [10]: 0,0,120,0,120,90,0,90,0,0
        - [4]: 40,0,40,90
        - [4]: 80,0,80,90
        - [4]: 0,30,120,30
        - [4]: 0,60,120,60
        - [10]: 48,34,72,34,72,56,48,56,48,34
        - [12]: 0,18,22,26,40,16,66,24,92,14,120,22
      labels[2]{x,y,text}:
        60,45,🌷
        60,76,☁
      text: 3分割の構図ガイドとピント枠
    - kind: chip
      text: "0.5"
    - kind: chip
      text: 1x ●
    - kind: chip
      text: "3"
    - kind: segments
      selected: 2
      items[4]: 動画,写真,ポートレート,パノラマ
    - kind: buttons
      items[3]{label,tone,mark}:
        🖼,neutral,
        ◉ 撮影,accent,cursor
        ⟲,neutral,
    - kind: slider
      text: 明るさ補正
      value: 55
~~~

A story that disappears after 24 hours: segmented progress at the top, the photo, a reply box and quick reactions:

~~~toon
ui-mock:
  title: ストーリーの閲覧画面
  chrome: phone
  theme: dark
  parts[8]:
    - kind: canvas
      text: 3枚中 2枚目
      lines[1]:
        - "━━━━━━━━━━━━  ━━━━━━──────  ────────────"
    - kind: appbar
      avatar: 🐧
      title: ぺんぎん食堂
      actions[2]: ⏸,✕
    - kind: text
      text: 5時間前・あと19時間で消えます
      look: muted
    - kind: image
      art: 🍜
      text: 本日のまかない　味噌バターコーン
    - kind: chip
      text: 📍 みかん町
    - kind: chip
      text: "# 今日のごはん"
    - kind: input
      text: メッセージを送信
      trailing: ❤
    - kind: buttons
      items[3]{label,tone,mark}:
        😍,neutral,
        👏,neutral,
        🔥,neutral,
~~~

A live stream viewer: the video with a LIVE badge and viewer count, flowing comments, a gift row and a comment box:

~~~toon
ui-mock:
  title: ライブ配信の視聴画面
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      avatar: 🎸
      title: 夜ふかし弾き語り
      actions[2]: ⤴,✕
    - kind: chip
      text: 🔴 LIVE
    - kind: chip
      text: 👁 1,284
    - kind: chip
      text: ⏱ 42:10
    - kind: image
      art: 🎤
      text: リクエスト曲を演奏中
    - kind: bubble
      text: 音がきれい！
      side: left
    - kind: bubble
      text: 次は冬の曲をお願いします
      side: left
      reaction: 👍
    - kind: toast
      icon: 🎁
      tone: accent
      text: そらまめ さんが 花束 を贈りました
    - kind: input
      leading: 💬
      text: コメントする
      trailing: 🎁
~~~

A Q&A thread in a browser: breadcrumb, the question card, a best answer, vote counts and an answer field:

~~~toon
ui-mock:
  title: 質問掲示板のスレッド
  chrome: browser
  window_title: qa.example.com/q/1024
  theme: light
  parts[9]:
    - kind: breadcrumb
      items[3]: ホーム,料理,質問
    - kind: card
      title: 炊飯器なしでご飯をおいしく炊くには？
      text: 鍋で炊くと底がこげます。火加減と時間を教えてください。
      note: はるまき さん・2時間前・回答 3
      tone: info
    - kind: chip
      text: "# 自炊"
    - kind: chip
      text: 解決済み ✓
    - kind: stats
      items[3]{label,value}:
        役に立った,"42"
        回答,"3"
        閲覧,"1,205"
    - kind: card
      title: ✓ ベストアンサー
      text: 沸とうしたら弱火で10分、火を止めて10分むらします。
      note: おこげ博士 さん・▲ 28
      action: 役に立った
      tone: success
    - kind: accordion
      items[2]{text,open}:
        ほかの回答（2件）,false
        関連する質問,false
    - kind: field
      label: 回答を書く
      text: 土鍋なら…
      note: 投稿の前にガイドラインをご確認ください
    - kind: buttons
      items[2]{label,tone,mark}:
        下書き保存,neutral,
        回答する,accent,cursor
~~~

A quick poll in a dialog: one question with radio options, the running result as bars and a vote button:

~~~toon
ui-mock:
  title: 投票のダイアログ
  chrome: dialog
  window_title: みんなの投票
  theme: light
  parts[7]:
    - kind: text
      text: 忘年会の料理、どれがいい？
      look: heading
    - kind: text
      text: 1つ選択・あと2日・84人が投票
      look: muted
    - kind: radio
      selected: 2
      items[4]: 🍲 鍋,🍣 すし,🍕 ピザ,🥗 おまかせ
    - kind: divider
      text: 途中経過
    - kind: bars
      items[4]{label,value,note,tone}:
        🍲 鍋,45,38票,success
        🍣 すし,30,25票,accent
        🍕 ピザ,17,14票,
        🥗 おまかせ,8,7票,
    - kind: toggle
      text: 名前を出さずに投票
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで,neutral,
        投票する,accent,cursor
~~~

A language lesson exercise: lesson progress, hearts, a sentence to build from a bank of word keys and a check button:

~~~toon
ui-mock:
  title: 語学学習のレッスン
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ✕
      title: レッスン 3
      actions[1]: ❤3
    - kind: progress
      text: 6 / 10 問
      value: 60
    - kind: text
      text: この文を英語にしましょう
      look: heading
    - kind: bubble
      text: 私は毎朝コーヒーを飲みます。
      side: left
      tone: info
    - kind: field
      label: あなたの答え
      text: I drink coffee
      note: 単語をタップして並べます。線で消えた札は使った札
    - kind: cells
      look: keys
      rows[2]:
        - [4]: I,drink,coffee,every
        - [4]: morning,tea,night,eat
      off[3]: I,drink,coffee
      chosen[1]: every
    - kind: toast
      icon: 🔥
      tone: warning
      text: 7日連続で学習中
    - kind: buttons
      items[2]{label,tone,mark}:
        スキップ,neutral,
        答え合わせ,success,cursor
~~~

A four-choice quiz on a handheld: the question number and score, a timer bar, the question and four large lettered answer keys:

~~~toon
ui-mock:
  title: 携帯ゲーム機のクイズ
  chrome: handheld
  theme: dark
  parts[6]:
    - kind: stats
      items[3]{label,value}:
        問題,7/10
        正解,"5"
        点,"500"
    - kind: progress
      text: のこり時間
      value: 70
    - kind: text
      text: 1日がいちばん長い惑星はどれ？
      look: heading
    - kind: cells
      look: keys
      rows[2]:
        - [2]: Ⓐ 地球,Ⓑ 金星
        - [2]: Ⓒ 火星,Ⓓ 木星
      chosen[1]: Ⓑ 金星
      off[1]: Ⓓ 木星
    - kind: toast
      icon: 💡
      tone: info
      text: ヒント：太陽に近いほうから2番目（木星は消しました）
    - kind: buttons
      items[2]{label,tone,mark}:
        Ⓑ もどる,neutral,
        Ⓐ けってい,accent,cursor
~~~

A weekly school timetable: a period-by-weekday grid with today's column tinted, a day switch and today's next class:

~~~toon
ui-mock:
  title: 時間割
  chrome: phone
  window_title: 時間割
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: 2年B組　後期
      actions[1]: ✎
    - kind: segments
      selected: 1
      items[2]: 週,今日
    - kind: cells
      look: grid
      header: true
      rows[6]:
        - [6]: 限,月,火,水,木,金
        - [6]: 1,国語,数学,英語,理科,社会
        - [6]: 2,数学,体育,国語,英語,数学
        - [6]: 3,理科,英語,数学,音楽,国語
        - [6]: 4,社会,国語,美術,自習,体育
        - [6]: 5,英語,理科,美術,国語,総合
      chosen[1]: r4c4
      tones[7]{cell,tone}:
        r1c4,info
        r2c4,info
        r3c4,info
        r4c4,info
        r5c4,info
        r6c4,info
        自習,warning
    - kind: text
      text: 色の列は今日（水）、太い枠はつぎの授業。昼休みは4時間目のあと
      look: muted
    - kind: card
      title: つぎは 3時間目　数学
      text: 10:50〜11:40・2年B組教室
      note: 持ち物　コンパス・定規
      tone: accent
    - kind: toast
      icon: ⚠
      tone: warning
      text: 木曜4時間目は自習に変更
    - kind: checklist
      items[3]{text,checked}:
        数学のワーク p.42,true
        英単語テストの勉強,false
        美術の絵の具,false
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        時間割,▦
        課題,✎
        連絡,✉
        設定,⚙
~~~

A printed report card on paper: term summary tiles, a subject table with grades, grade bars, and a teacher's comment:

~~~toon
ui-mock:
  title: 成績表
  chrome: paper
  parts[8]:
    - kind: text
      text: 通知表　2学期
      look: heading
    - kind: text
      text: 2年B組 14番　見本 花子
      look: muted
    - kind: stats
      items[3]{label,value}:
        平均,"4.1"
        出席,58/60日
        順位,12/34
    - kind: table
      rows[6]:
        - [4]: 教科,評定,テスト,前期比
        - [4]: 国語,"4","82",→
        - [4]: 数学,"5","94",↑
        - [4]: 英語,"4","78",↑
        - [4]: 理科,"3","65",↓
        - [4]: 社会,"4","80",→
    - kind: bars
      items[5]{label,value,note,tone}:
        国語,80,"4",
        数学,100,"5",success
        英語,80,"4",
        理科,60,"3",warning
        社会,80,"4",
    - kind: divider
      text: 所見
    - kind: text
      text: 数学の発表が増え、班の活動でもよくまとめ役を務めました。
    - kind: checklist
      items[2]{text,checked}:
        保護者 確認,false
        担任 確認,true
~~~

An online course lesson page: the video and course progress beside a chapter sidebar, and next-lesson buttons:

~~~toon
ui-mock:
  title: オンライン講座の受講ページ
  chrome: browser
  window_title: learn.example.com/photo/2-3
  theme: light
  parts[4]:
    - kind: breadcrumb
      items[3]: 講座一覧,はじめての写真,2-3 光の向き
    - kind: columns
      items[2]:
        - title: 2-3 光の向き（8:40）
          wide: true
          parts[4]:
            - kind: image
              art: ▶
            - kind: slider
              text: "03:12 / 08:40・字幕 オン・1.0倍"
              value: 37
            - kind: progress
              text: 講座の進み具合　7 / 18 レッスン
              value: 39
            - kind: toast
              icon: 🏅
              tone: success
              text: 2章を終えると修了バッジがもらえます
        - title: はじめての写真
          parts[3]:
            - kind: tabs
              selected: 1
              items[3]: 目次,ノート,質問
            - kind: accordion
              items[3]{text,open}:
                1章　カメラの持ち方 ✓,false
                2章　光を見る（3/5）,true
                3章　構図,false
            - kind: checklist
              items[3]{text,checked}:
                2-1 明るさ,true
                2-2 影,true
                2-3 光の向き,false
    - kind: buttons
      items[2]{label,tone,mark}:
        ‹ 前へ,neutral,
        完了して次へ ›,accent,cursor
    - kind: text
      text: 資料（見本）は目次の下からひらけます
      look: muted
~~~

A dictionary entry: the search box, headword with reading, numbered senses, examples and related words:

~~~toon
ui-mock:
  title: 辞書の検索結果
  chrome: phone
  window_title: 辞書
  theme: light
  parts[9]:
    - kind: input
      leading: 🔍
      text: こもれび
      trailing: ✕
    - kind: segments
      selected: 1
      items[3]: 国語,英和,類語
    - kind: text
      text: 木漏れ日【こもれび】
      look: heading
    - kind: chip
      text: 名詞
    - kind: chip
      text: 🔊 発音
    - kind: chip
      text: ☆ 単語帳へ
    - kind: card
      title: ① 意味
      text: 木の葉のあいだからさしこむ日の光。
      note: 例　木漏れ日の中を歩く。
      tone: info
    - kind: accordion
      items[3]{text,open}:
        類語　日だまり・薄日,true
        英語　sunlight through leaves,false
        漢字　木・漏・日,false
    - kind: rows
      items[3]{text,icon,note}:
        木枯らし,🕘,さっき
        こだま,🕘,昨日
        小春日和,☆,単語帳
~~~

A translator: a language pair with a swap, the source field, the translated card and input-mode buttons:

~~~toon
ui-mock:
  title: 翻訳画面
  chrome: phone
  window_title: 翻訳
  theme: light
  parts[8]:
    - kind: appbar
      title: 翻訳
      actions[2]: ☆,🕘
    - kind: select
      items[3]: 日本語,⇄,英語
    - kind: field
      label: 原文
      text: 駅までの道を教えてください。
      note: 14 / 500 文字
    - kind: card
      title: Could you tell me the way to the station?
      text: ていねいな言い方
      note: 🔊 読み上げ・⧉ コピー
      action: 共有
      tone: info
    - kind: accordion
      items[2]{text,open}:
        ほかの言い方（2）,true
        単語ごとの意味,false
    - kind: toggle
      text: ていねいな表現にする
      on: true
    - kind: buttons
      items[3]{label,tone,mark}:
        🎙 音声,neutral,
        📷 カメラ,neutral,
        💬 会話,accent,
    - kind: toast
      icon: ⬇
      tone: neutral
      text: 英語はオフラインでも使えます
~~~

A voice assistant listening sheet: the heard phrase, a waveform, an answer card and follow-up suggestions:

~~~toon
ui-mock:
  title: 音声アシスタント
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "7:02"
      icons[3]: 📶,🛜,🔋
    - kind: text
      text: 聞き取り中…
      look: muted
    - kind: bubble
      text: 明日の朝7時に起こして
      side: right
    - kind: canvas
      tone: accent
      lines[3]:
        - "   ▂▄▆█▆▄▂ ▁▃▅▇▅▃▁ ▂▄▆█▆▄▂ ▁▃▅▃▁   "
        - "──────────────── 🎙 ────────────────"
        - "   ▔▀▀█▀▀▔ ▔▔▀▀▀▔▔ ▔▀▀█▀▀▔ ▔▔▀▔▔   "
    - kind: card
      title: ⏰ 7:00 にアラームをセットしました
      text: 明日（火）・1回だけ
      action: 変更
      tone: success
    - kind: chip
      text: 6時半にして
    - kind: chip
      text: 明日の天気は？
    - kind: buttons
      items[3]{label,tone,mark}:
        ⌨,neutral,
        🎙,accent,cursor
        ✕,neutral,
~~~

An AI chat in a window: a history sidebar beside the conversation with a structured answer, a model picker and the prompt box:

~~~toon
ui-mock:
  title: AIチャットの相談画面
  chrome: window
  window_title: あおぞらAI ― 新しいチャット
  theme: light
  parts[5]:
    - kind: select
      text: モデル
      items[2]: 標準,じっくり考える
    - kind: columns
      items[2]:
        - title: 履歴
          parts[2]:
            - kind: buttons
              items[1]{label,tone,mark}:
                ＋ 新しいチャット,neutral,
            - kind: rows
              items[3]{text,icon,note}:
                北国旅行の持ち物,💬,いま
                作りおきの献立,💬,昨日
                読書感想文の書き出し,💬,12/25
        - title: 北国旅行の持ち物
          wide: true
          parts[6]:
            - kind: bubble
              text: 3泊4日の北国旅行、持ち物を表にして
              side: right
            - kind: bubble
              text: 冬の北国向けに、重ね着を中心にまとめました。
              side: left
              reaction: 👍
            - kind: table
              rows[4]:
                - [3]: 分類,持ち物,数
                - [3]: 服,厚手の上着,"1"
                - [3]: 服,あたたかい肌着,"3"
                - [3]: 小物,手ぶくろ・帽子,各1
            - kind: chip
              text: ⧉ コピー
            - kind: chip
              text: ↻ 作りなおす
            - kind: chip
              text: 👎
    - kind: toast
      icon: ℹ
      tone: neutral
      text: AIの回答はまちがうことがあります
    - kind: input
      leading: 📎
      text: 続けて質問する
      trailing: ➤
    - kind: text
      text: 今日はあと 18 回まで送れます
      look: muted
~~~

An image generator: the prompt field, style pickers and a detail slider beside a grid of four results:

~~~toon
ui-mock:
  title: 画像生成の作成画面
  chrome: window
  window_title: おえかきAI
  theme: dark
  parts[2]:
    - kind: columns
      items[2]:
        - title: 指示
          parts[4]:
            - kind: field
              label: どんな絵を作りますか
              text: 雪の森を歩く白いきつね、水彩、朝の光
              note: 入れたくないもの　文字、枠
            - kind: select
              text: 画風・大きさ
              items[3]: 水彩,正方形,4枚
            - kind: slider
              text: 細かさ
              value: 72
            - kind: buttons
              items[2]{label,tone,mark}:
                🎲 おまかせ,neutral,
                ✨ 生成する,accent,cursor
        - title: 今回の4枚
          wide: true
          parts[4]:
            - kind: progress
              text: 生成中　3 / 4 枚
              value: 75
            - kind: gallery
              columns: 2
              items[4]{title,note,art,tone}:
                案1,完了,🦊,success
                案2,完了,🌲,success
                案3,完了,❄,success
                案4,生成中,…,neutral
            - kind: chip
              text: ⬇ 保存
            - kind: chip
              text: ⤢ 高画質にする
    - kind: text
      text: 今月の残り 46 回・生成した絵はAI生成と表示されます
      look: muted
~~~

A video editor: a clip bin beside the preview and transport buttons, and the tracks as bars on one shared time scale:

~~~toon
ui-mock:
  title: 動画編集のタイムライン
  chrome: window
  window_title: 旅のまとめ.proj ― 動画編集
  theme: dark
  parts[7]:
    - kind: tabs
      selected: 2
      items[4]: 素材,編集,文字,書き出し
    - kind: columns
      items[2]:
        - title: 素材
          parts[1]:
            - kind: rows
              items[3]{text,icon,note}:
                出発.mp4,🎞,0:09
                海辺.mp4,🎞,0:10
                夕食.jpg,🖼,0:05
        - title: プレビュー
          wide: true
          parts[2]:
            - kind: image
              art: 🎬
              text: 00:07 / 00:24
            - kind: buttons
              items[3]{label,tone,mark}:
                ⏮,neutral,
                ▶,accent,cursor
                ✂ 分割,neutral,
    - kind: bars
      items[8]{label,from,value,note,tone}:
        文字 題名,12,21,3〜8秒,info
        文字 おわり,88,12,21〜24秒,info
        映像 出発,0,38,0〜9秒,accent
        映像 海辺,38,41,9〜19秒,accent
        映像 夕食,79,21,19〜24秒,accent
        BGM 冬の朝,0,100,0〜24秒,success
        声 語り1,12,25,3〜9秒,warning
        声 語り2,54,25,13〜19秒,warning
    - kind: text
      text: 左端が0秒、右端が24秒。再生ヘッドは 7秒（出発の途中）
      look: muted
    - kind: slider
      text: 拡大
      value: 40
    - kind: toggle
      text: クリップを吸着
      on: true
    - kind: toast
      icon: 💾
      tone: success
      text: 自動保存しました
~~~

A comment section under a post: count and sort, threaded comments with likes, a pinned comment and the input box:

~~~toon
ui-mock:
  title: コメント欄
  chrome: phone
  window_title: コメント
  theme: light
  parts[9]:
    - kind: appbar
      leading: ⌄
      title: コメント 128
      actions[1]: ⇅
    - kind: segments
      selected: 1
      items[2]: 人気順,新着順
    - kind: toast
      icon: 📌
      tone: info
      text: 投稿者が固定：レシピは概要欄にあります
    - kind: bubble
      text: 焼き色がきれい！オーブンは何度ですか？
      side: left
      reaction: ❤
    - kind: bubble
      text: 180度で25分です。ありがとう！
      side: right
      tone: accent
    - kind: bubble
      text: 週末に作ってみます
      side: left
    - kind: accordion
      items[1]{text,open}:
        返信 6件を表示,false
    - kind: chip
      text: 🚩 報告
    - kind: input
      leading: 🙂
      text: コメントを追加
      trailing: ➤
~~~

An event announcement page: a hero banner, a large countdown, date/place facts, the programme as a timeline and a sign-up button:

~~~toon
ui-mock:
  title: イベント告知ページ
  chrome: browser
  window_title: event.example.com/winter-market
  theme: light
  parts[10]:
    - kind: image
      art: 🎪
      text: みかん町　冬の手づくり市
    - kind: chip
      text: 参加無料
    - kind: chip
      text: 雨天決行
    - kind: text
      text: あと19日
      look: display
    - kind: rows
      items[3]{text,icon,note}:
        "1月16日（土）10:00〜16:00",📅,
        みかん町 中央広場,📍,駅から徒歩8分
        出店 42・ワークショップ 5,🛍,
    - kind: stats
      items[2]{label,value}:
        参加予定,"312"
        残り席,"24"
    - kind: timeline
      items[4]{time,text,note}:
        "10:00",開場・朝市,広場
        "13:00",リース作り教室,テントA・材料費 800円
        "15:00",弾き語りライブ,ステージ
        "16:00",閉場,
    - kind: accordion
      items[2]{text,open}:
        持ち物・注意,false
        よくある質問,false
    - kind: progress
      text: ワークショップの申し込み 26 / 50
      value: 52
    - kind: buttons
      items[2]{label,tone,mark}:
        📅 予定に追加,neutral,
        参加を申し込む,accent,cursor
~~~

### Device, system and state screens (22)

A phone lock screen with a very large clock, stacked notifications and a passcode keypad of large keys:

~~~toon
ui-mock:
  title: ロック画面
  chrome: phone
  theme: dark
  parts[8]:
    - kind: statusbar
      time: "7:42"
      icons[3]: 📶,🛜,🔋
    - kind: text
      text: "7:42"
      look: display
    - kind: text
      text: 12月28日 月曜日 ☁ 6℃
      look: muted
    - kind: toast
      icon: ✉
      tone: info
      text: メール 2件の新着
    - kind: toast
      icon: 📅
      tone: neutral
      text: "10:00 定例の打ち合わせ"
    - kind: text
      text: パスコードを入力　● ● ○ ○ ○ ○
      look: muted
    - kind: cells
      look: keys
      rows[4]:
        - [3]: 1,2,3
        - [3]: 4,5,6
        - [3]: 7,8,9
        - [3]: 緊急,0,⌫
      tones[1]{cell,tone}:
        緊急,danger
    - kind: buttons
      items[2]{label,tone,mark}:
        🔦,neutral,
        📷,neutral,
~~~

A phone home screen with an app icon grid, a search pill and a dock:

~~~toon
ui-mock:
  title: ホーム画面のアプリ一覧
  chrome: phone
  theme: light
  parts[5]:
    - kind: statusbar
      time: "9:05"
      icons[3]: 📶,🛜,🔋
    - kind: gallery
      columns: 4
      items[8]{title,note,art,tone}:
        メール,"3",✉,info
        予定,,📅,neutral
        写真,,🖼,neutral
        地図,,🗺,success
        メモ,,📝,warning
        時計,,⏰,neutral
        天気,,⛅,info
        設定,"1",⚙,neutral
    - kind: input
      leading: 🔍
      text: 検索
      trailing: 🎙
    - kind: divider
      text: "● ○ ○"
    - kind: nav
      items[4]{label,icon}:
        ,📞
        ,💬
        ,🌐
        ,🎵
~~~

A calculator with a very large result, a mode switch and a keypad of large keys with tinted operators:

~~~toon
ui-mock:
  title: 電卓
  chrome: phone
  theme: dark
  parts[5]:
    - kind: segments
      selected: 1
      items[3]: 標準,関数,換算
    - kind: text
      text: 1280 × 1.1 =
      look: muted
    - kind: text
      text: "1,408"
      look: display
    - kind: cells
      look: keys
      rows[5]:
        - [4]: AC,±,"%",÷
        - [4]: 7,8,9,×
        - [4]: 4,5,6,−
        - [4]: 1,2,3,＋
        - [4]: 0,"00",".",＝
      chosen[1]: ＝
      tones[6]{cell,tone}:
        AC,danger
        ÷,warning
        ×,warning
        −,warning
        ＋,warning
        ＝,accent
    - kind: chip
      text: 🕘 履歴 3件
~~~

A clock app whose tabs switch between alarms, world clock and timer, with a switch per alarm and a very large timer countdown:

~~~toon
ui-mock:
  title: 時計とアラーム
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      title: アラーム
      actions[2]: ＋,⋯
    - kind: toggle
      text: "6:30 平日"
      on: true
    - kind: toggle
      text: "7:15 ごみの日（火・金）"
      on: true
    - kind: toggle
      text: "9:00 休日"
      on: false
    - kind: toast
      icon: ⏰
      tone: info
      text: 次のアラームまで 10時間48分
    - kind: text
      text: "03:12"
      look: display
    - kind: progress
      text: ⏳ タイマー（5分のうち残り 64%）
      value: 64
    - kind: buttons
      items[2]{label,tone,mark}:
        ⏸ 一時停止,accent,cursor
        ✕ 取消,neutral,
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        アラーム,⏰
        世界時計,🌐
        タイマー,⏳
        計測,⏱
~~~

A desktop file manager with a breadcrumb, a sidebar of places beside the file table, a view switch and a status line:

~~~toon
ui-mock:
  title: ファイル管理
  chrome: window
  window_title: 書類 — ファイル
  theme: light
  parts[5]:
    - kind: breadcrumb
      items[3]: ホーム,書類,2026年度
    - kind: input
      leading: 🔍
      text: このフォルダを検索
      trailing: ⇅
    - kind: columns
      items[2]:
        - title: 場所
          parts[2]:
            - kind: menu
              selected: 2
              items[5]: 🏠 ホーム,📄 書類,🖼 写真,⬇ 受け取り,🗑 ごみ箱
            - kind: bars
              items[1]{label,value,note,tone}:
                💾 本体,54,空き 118GB,info
        - title: 2026年度
          wide: true
          parts[3]:
            - kind: segments
              selected: 1
              items[2]: ☰ 一覧,▦ アイコン
            - kind: cells
              look: grid
              header: true
              rows[5]:
                - [4]: 名前,種類,サイズ,更新日
                - [4]: 📁 見積,フォルダ,4項目,12/20
                - [4]: 📁 議事録,フォルダ,12項目,12/24
                - [4]: 📄 計画書.pdf,PDF,1.2MB,12/18
                - [4]: 📊 集計.csv,CSV,48KB,12/27
              chosen[1]: 📄 計画書.pdf
            - kind: menu
              selected: 2
              items[5]: 開く,名前を変更,コピー,移動,ごみ箱へ
    - kind: divider
    - kind: text
      text: 4項目のうち 1項目を選択 ・ 空き 118GB
      look: muted
~~~

A web search results page with a query box, result-type tabs, result cards and pagination:

~~~toon
ui-mock:
  title: 検索結果
  chrome: browser
  window_title: search.example.com
  theme: light
  parts[8]:
    - kind: input
      leading: 🔍
      text: 自転車 空気入れ 選び方
      trailing: ✕
    - kind: tabs
      selected: 1
      items[4]: すべて,画像,動画,ニュース
    - kind: text
      text: 約 1,240件 ・ 0.31秒
      look: muted
    - kind: card
      title: 空気入れの選び方 — くらしの手帖
      text: バルブの形は3種類。まず自分の自転車の口金を確かめます。
      note: example.com › くらし
    - kind: card
      title: 初めての空気入れ、失敗しない3つの点
      text: 圧力計つき・軽さ・収納のしやすさで比べました。
      note: example.org › 特集
    - kind: accordion
      items[2]{text,open}:
        空気はどのくらいの頻度で入れる？,true
        口金の種類の見分け方は？,false
    - kind: chip
      text: 関連 携帯ポンプ
    - kind: pagination
      count: 5
      selected: 1
~~~

An app store detail page with the icon, a get button, a very large score beside the bars of each star count, screenshots and collapsible details:

~~~toon
ui-mock:
  title: アプリストアの詳細
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: アプリ
      actions[1]: ⇪
    - kind: card
      title: 🍊 みかんメモ
      text: さっと書ける、かんたんメモ帳
      note: 仕事効率化 ・ アプリ内課金なし
      action: 入手
      tone: accent
    - kind: stats
      items[3]{label,value}:
        評価,"4.6"
        年齢,4+
        サイズ,24MB
    - kind: columns
      items[2]:
        - parts[3]:
            - kind: text
              text: "4.6"
              look: display
            - kind: rating
              value: 5
            - kind: text
              text: "1,280件の評価"
              look: muted
        - wide: true
          parts[1]:
            - kind: bars
              items[5]{label,value,note,tone}:
                ★5,72,922件,success
                ★4,19,243件,success
                ★3,5,64件,warning
                ★2,2,26件,danger
                ★1,2,25件,danger
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        一覧,,☰,neutral
        編集,,✎,neutral
        検索,,🔍,neutral
    - kind: accordion
      items[3]{text,open}:
        新機能 2.4,true
        プライバシー,false
        情報,false
    - kind: nav
      selected: 3
      items[4]{label,icon}:
        今日,☀
        ゲーム,🎮
        アプリ,▦
        検索,🔍
~~~

A password manager vault where every secret is masked, with a search box, entries and a strength warning:

~~~toon
ui-mock:
  title: パスワード管理
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: 🔐
      title: 保管庫
      actions[2]: ＋,⚙
    - kind: input
      leading: 🔍
      text: 保管庫を検索
      trailing: ⇅
    - kind: chip
      text: すべて 24
    - kind: chip
      text: ⚠ 弱い 2
    - kind: rows
      items[4]{text,icon,note}:
        みかん銀行,🏦,••••••••
        ことり通販,🛒,••••••••
        社内ポータル,🏢,••••••••
        図書館カード,📚,••••
    - kind: field
      label: ことり通販のパスワード
      text: ••••••••••••
      note: 同じものを2か所で使っています
      invalid: true
    - kind: buttons
      items[3]{label,tone,mark}:
        👁 表示,neutral,
        ⧉ コピー,accent,cursor
        ♻ 作り直す,neutral,
    - kind: toast
      icon: ✓
      tone: success
      text: コピーしました（30秒で消去）
~~~

A two-step verification dialog with a stepper, six code boxes as a row of cells and a resend hint:

~~~toon
ui-mock:
  title: 二段階認証
  chrome: dialog
  window_title: 本人確認
  theme: light
  parts[8]:
    - kind: stepper
      selected: 2
      items[3]: パスワード,確認コード,完了
    - kind: text
      text: 認証アプリに表示された6桁のコードを入力してください。
    - kind: cells
      look: keys
      rows[1]:
        - [6]: 4,8,1,▏,・,・
      chosen[1]: r1c4
    - kind: progress
      text: "残り 0:24 で次のコードに切り替わります"
      value: 80
    - kind: checklist
      items[1]{text,checked}:
        この端末を30日間信頼する,false
    - kind: buttons
      items[2]{label,tone,mark}:
        戻る,neutral,
        確認,accent,cursor
    - kind: divider
      text: 届かないとき
    - kind: rows
      items[2]{text,icon,note}:
        メールで受け取る,✉,u***@example.com
        予備コードを使う,🔑,残り8個
~~~

A cookie consent banner over a page, with a switch per category and accept or reject buttons:

~~~toon
ui-mock:
  title: Cookieの同意
  chrome: browser
  window_title: shop.example.com
  theme: light
  parts[8]:
    - kind: lines
      count: 3
    - kind: card
      title: 🍪 Cookieの使用について
      text: 表示の改善と利用状況の把握のためにCookieを使います。
      note: いつでも設定から変更できます
      tone: info
    - kind: toggle
      text: 必須（常にオン）
      on: true
    - kind: toggle
      text: 分析
      on: false
    - kind: toggle
      text: 広告
      on: false
    - kind: accordion
      items[1]{text,open}:
        くわしい説明,false
    - kind: buttons
      items[3]{label,tone,mark}:
        必須のみ,neutral,cursor
        選んだものを保存,neutral,
        すべて同意,accent,
    - kind: chip
      text: 📄 プライバシーポリシー
~~~

A 404 page with a very large number, a search box, a way home and suggested pages:

~~~toon
ui-mock:
  title: ページが見つからない（404）
  chrome: browser
  window_title: www.example.com/old-page
  theme: light
  parts[7]:
    - kind: text
      text: "404"
      look: display
    - kind: image
      art: 🧭
    - kind: text
      text: ページが見つかりません
      look: heading
    - kind: text
      text: 移動したか、アドレスが違うようです。
      look: muted
    - kind: input
      leading: 🔍
      text: サイト内を検索
    - kind: buttons
      items[2]{label,tone,mark}:
        ⌂ トップへ,accent,cursor
        ‹ 前のページ,neutral,
    - kind: rows
      items[3]{text,icon,note}:
        お知らせ,📣,
        よくある質問,❓,
        お問い合わせ,✉,
~~~

An empty state with an illustration, one line of explanation and a single primary action:

~~~toon
ui-mock:
  title: 空の状態
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: お気に入り
      actions[1]: 🔍
    - kind: segments
      selected: 2
      items[2]: すべて,お気に入り
    - kind: image
      art: 📭
    - kind: text
      text: まだ何もありません
      look: heading
    - kind: text
      text: ☆ を押すと、ここに集まります。
      look: muted
    - kind: buttons
      items[1]{label,tone,mark}:
        ＋ 探しに行く,accent,cursor
    - kind: nav
      selected: 3
      items[4]{label,icon}:
        ホーム,⌂
        探す,🔍
        お気に入り,☆
        自分,◯
~~~

A loading skeleton where grey placeholders hold the layout of an avatar beside its text, an image and cards:

~~~toon
ui-mock:
  title: 読み込み中のスケルトン
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: ホーム
      actions[1]: 🔔
    - kind: columns
      items[2]:
        - parts[1]:
            - kind: image
              art: ░░
        - wide: true
          parts[1]:
            - kind: lines
              count: 2
    - kind: image
      art: ░░░░
    - kind: lines
      count: 3
    - kind: columns
      items[2]:
        - parts[2]:
            - kind: image
              art: ░░
            - kind: lines
              count: 1
        - parts[2]:
            - kind: image
              art: ░░
            - kind: lines
              count: 1
    - kind: divider
    - kind: progress
      text: 読み込み中…
      value: 40
    - kind: nav
      items[4]{label,icon}:
        ,⌂
        ,🔍
        ,🔔
        ,◯
~~~

An offline screen with a banner, a retry button and the content saved on the device:

~~~toon
ui-mock:
  title: オフライン
  chrome: phone
  theme: light
  parts[8]:
    - kind: statusbar
      time: "18:20"
      icons[2]: ✈,🔋
    - kind: toast
      icon: ⚠
      tone: danger
      text: インターネットに接続していません
    - kind: image
      art: 📡
      text: 接続を確かめています
    - kind: buttons
      items[2]{label,tone,mark}:
        ↻ 再試行,accent,cursor
        ⚙ 通信の設定,neutral,
    - kind: toggle
      text: ✈ 機内モード
      on: true
    - kind: divider
      text: 保存済みは読めます
    - kind: rows
      items[3]{text,icon,note}:
        朝のニュースまとめ,📰,保存済み
        旅のしおり,🧳,保存済み
        レシピ帳,🍳,一部のみ
    - kind: text
      text: 最終更新 17:52
      look: muted
~~~

An update prompt dialog with the new version, collapsible release notes, download progress and later or now buttons:

~~~toon
ui-mock:
  title: アップデートの案内
  chrome: dialog
  window_title: ソフトウェア更新
  theme: light
  parts[8]:
    - kind: image
      art: ⬆
    - kind: text
      text: バージョン 5.2 を利用できます
      look: heading
    - kind: text
      text: いま 5.1 ・ 320MB ・ 約6分
      look: muted
    - kind: accordion
      items[3]{text,open}:
        新しくなったこと,true
        直した不具合,false
        対応する機種,false
    - kind: progress
      text: ダウンロード中 198MB / 320MB
      value: 62
    - kind: toggle
      text: 夜間に自動で更新する
      on: true
    - kind: toast
      icon: 🔌
      tone: warning
      text: 電源につないだままにしてください
    - kind: buttons
      items[2]{label,tone,mark}:
        あとで,neutral,
        今すぐ再起動,accent,cursor
~~~

A permission request dialog that says why the app asks, with a small map of the two accuracies and the three usual choices:

~~~toon
ui-mock:
  title: 権限の要求
  chrome: dialog
  theme: light
  parts[5]:
    - kind: text
      text: 「おさんぽ地図」に位置情報の使用を許可しますか？
      look: heading
    - kind: text
      text: 現在地の周りの道と、歩いた距離を表示するために使います。
      look: muted
    - kind: image
      lines[5]:
        - [4]: 0,30,160,30
        - [4]: 0,70,160,70
        - [4]: 50,0,50,90
        - [4]: 120,0,120,90
        - [10]: 62,40,108,40,108,62,62,62,62,40
      dots[2]:
        - [3]: 85,51,4
        - [3]: 85,51,34
      labels[2]{x,y,text}:
        85,80,おおよそ
        85,22,正確 📍
      text: 大きい円がおおよその位置、点が正確な位置
    - kind: radio
      selected: 2
      items[3]: 1度だけ許可,アプリの使用中は許可,許可しない
    - kind: toggle
      text: 正確な位置情報
      on: false
~~~

A small watch face with a very large time, activity levels as bars and glanceable tiles:

~~~toon
ui-mock:
  title: スマートウォッチ
  chrome: watch
  theme: dark
  parts[6]:
    - kind: text
      text: "10:09"
      look: display
    - kind: text
      text: 月 28 ・ ☁ 6℃
      look: muted
    - kind: bars
      items[3]{label,value,note,tone}:
        🔥 ムーブ,82,410kcal,danger
        🏃 運動,60,18分,success
        🧍 立つ,75,9時間,info
    - kind: stats
      items[3]{label,value}:
        ♥ 心拍,"72"
        👣 歩数,"6,480"
        🔋,"68%"
    - kind: toast
      icon: 💬
      tone: info
      text: 佐藤さん「着きました」
    - kind: buttons
      items[2]{label,tone,mark}:
        ✕,neutral,
        ↩ 返信,accent,cursor
~~~

A smart home panel with rooms, a switch per device, a brightness slider and scene buttons:

~~~toon
ui-mock:
  title: スマートホーム
  chrome: phone
  theme: dark
  parts[9]:
    - kind: appbar
      leading: 🏠
      title: わが家
      actions[2]: ＋,⚙
    - kind: segments
      selected: 1
      items[4]: リビング,寝室,台所,玄関
    - kind: stats
      items[3]{label,value}:
        室温,22℃
        湿度,48%
        電力,320W
    - kind: toggle
      text: 💡 天井の照明
      on: true
    - kind: slider
      text: 明るさ
      value: 70
    - kind: toggle
      text: ❄ エアコン 23℃
      on: true
    - kind: toggle
      text: 🔒 玄関の鍵
      on: true
    - kind: buttons
      items[3]{label,tone,mark}:
        ☀ おはよう,neutral,
        🎬 映画,accent,cursor
        🌙 おやすみ,neutral,
    - kind: nav
      items[3]{label,icon}:
        ホーム,🏠
        自動化,⚙
        履歴,🕘
~~~

A wide car navigation screen with a route map beside the next turn and the arrival figures:

~~~toon
ui-mock:
  title: 車載ナビ
  chrome: tv
  theme: dark
  parts[4]:
    - kind: columns
      items[2]:
        - title: 北が上 ・ 縮尺 200m
          wide: true
          parts[1]:
            - kind: image
              lines[6]:
                - [4]: 0,25,200,25
                - [4]: 0,75,200,75
                - [4]: 40,0,40,100
                - [4]: 110,0,110,100
                - [4]: 170,0,170,100
                - [10]: 40,8,40,25,110,25,110,75,170,75
              dots[2]:
                - [3]: 40,8,5
                - [3]: 170,75,4
              labels[5]{x,y,text}:
                56,8,▲ 自車
                75,33,みどり通り
                184,84,🏁 目的地
                185,33,⛽
                125,50,🚧
              text: 太い折れ線が案内の道
        - title: 次の案内
          parts[3]:
            - kind: text
              text: ↱ 300m
              look: display
            - kind: text
              text: みどり通り方面へ右折 ・ その先 ↑ 2.4km 直進
            - kind: pairs
              items[3]{label,value,look}:
                到着,"15:42",total
                残り,18分,
                距離,7.6km,
    - kind: toast
      icon: 🚧
      tone: warning
      text: 2km 先 工事で車線規制
    - kind: buttons
      items[3]{label,tone,mark}:
        🔍 目的地,neutral,
        🔇 音声,neutral,
        ✕ 案内終了,danger,
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        ナビ,🧭
        音楽,🎵
        電話,📞
        車両,🚗
~~~

A TV home screen in a wide set, with a featured banner, rows of content tiles and input sources:

~~~toon
ui-mock:
  title: テレビのホーム
  chrome: tv
  theme: dark
  parts[6]:
    - kind: tabs
      selected: 1
      items[5]: ホーム,映画,番組,アプリ,入力切替
    - kind: card
      title: 🎬 今夜のおすすめ「海辺の灯台」
      text: ドラマ ・ 全8話 ・ 字幕
      note: 続きから 第3話 12:40
      action: ▶ 再生
      tone: accent
    - kind: divider
      text: 続きを見る
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        海辺の灯台,第3話,🌊,accent
        森の食堂,第1話,🍲,neutral
        星空さんぽ,45分,✨,neutral
        ねこ日和,第7話,🐈,neutral
    - kind: gallery
      columns: 4
      items[4]{title,note,art,tone}:
        動画,,▶,info
        音楽,,♪,success
        写真,,🖼,neutral
        設定,,⚙,neutral
    - kind: text
      text: ◀ ▶ で選ぶ ・ 決定で開く ・ 戻るで閉じる
      look: muted
~~~

A print dialog with the settings in one column and the page preview beside them, and the sheets to be used as name–value lines:

~~~toon
ui-mock:
  title: 印刷ダイアログ
  chrome: dialog
  window_title: 印刷
  theme: light
  parts[4]:
    - kind: columns
      items[2]:
        - title: 設定
          wide: true
          parts[6]:
            - kind: select
              text: プリンター
              items[1]: 2階 複合機（準備完了）
            - kind: cells
              look: keys
              rows[1]:
                - [4]: 部数,－,2,＋
              chosen[1]: r1c3
            - kind: radio
              selected: 2
              items[3]: すべて,ページ指定,選択した部分
            - kind: field
              label: ページ
              text: "1-3, 5"
              note: 全 8ページ
            - kind: segments
              selected: 1
              items[2]: ▯ 縦,▭ 横
            - kind: select
              items[3]: A4,白黒,両面（長辺）
        - title: 仕上がり
          parts[2]:
            - kind: canvas
              lines[6]:
                - "┌────────────┐"
                - "│ ━━━━━━     │"
                - "│ ────────── │"
                - "│ ───────    │"
                - "│ ▦▦▦  ───── │"
                - "└────────────┘"
            - kind: pagination
              count: 4
              selected: 1
    - kind: pairs
      items[3]{label,value,look}:
        印刷するページ,4ページ,
        1部の紙（両面）,2枚,
        使う紙 2部,4枚,total
    - kind: toggle
      text: PDFとして保存
      on: false
    - kind: buttons
      items[2]{label,tone,mark}:
        キャンセル,neutral,
        🖨 印刷,accent,cursor
~~~

A storage usage screen with a total bar, the breakdown as bars laid end to end and clean-up suggestions:

~~~toon
ui-mock:
  title: ストレージの使用量
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: ストレージ
    - kind: progress
      text: 98GB / 128GB 使用中
      value: 77
    - kind: bars
      items[5]{label,from,value,note,tone}:
        🖼 写真と動画,0,36,46GB,accent
        ▦ アプリ,36,23,30GB,info
        📄 書類,59,11,14GB,success
        ⚙ システム,70,7,8GB,neutral
        空き,77,23,30GB,
    - kind: toast
      icon: 💡
      tone: info
      text: 整理すると 12GB 空けられます
    - kind: checklist
      items[3]{text,checked}:
        ごみ箱を空にする（3.2GB）,true
        重複した写真（5.1GB）,true
        使っていないアプリ（3.7GB）,false
    - kind: pairs
      items[2]{label,value,look}:
        選んだ 2件で空く量,8.3GB,total
        整理したあとの空き,38.3GB,muted
    - kind: buttons
      items[1]{label,tone,mark}:
        🧹 選んだものを整理,accent,cursor
    - kind: text
      text: 最終確認 今日 9:12
      look: muted
~~~

### Records, daily life and money (22)

A step counter with number tiles, a bar per day of the week and a day/week/month switch:

~~~toon
ui-mock:
  title: 歩数の記録
  chrome: phone
  theme: light
  parts[7]:
    - kind: statusbar
      time: "07:42"
      icons[3]: 📶,🛜,🔋
    - kind: appbar
      leading: ☰
      title: 歩数
      actions[1]: 📅
    - kind: segments
      selected: 2
      items[3]: 日,週,月
    - kind: stats
      items[3]{label,value}:
        今日,"6,214"
        距離,4.1km
        階段,"8"
    - kind: bars
      items[6]{label,value,note,tone}:
        月,81,"8,120",
        火,65,"6,480",
        水,100,"10,032",success
        木,84,"8,406",
        金,50,"4,950",warning
        土（今日）,62,"6,214",accent
    - kind: rows
      items[3]{text,icon,note}:
        朝の散歩,🚶,"2,104歩"
        通勤,🚉,"3,020歩"
        買い物,🛒,"1,090歩"
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        歩数,👣
        記録,☰
        なかま,웃
        設定,⚙
~~~

A sleep log with the night's stages as stretches of bars, a table of recent nights and an alarm switch:

~~~toon
ui-mock:
  title: 睡眠の記録
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 昨夜の睡眠
      actions[1]: ⋯
    - kind: stats
      items[3]{label,value}:
        就寝,"23:40"
        起床,"06:35"
        時間,6時間55分
    - kind: text
      text: 眠りの深さ（左が就寝、右が起床）
      look: muted
    - kind: bars
      items[7]{label,from,value,note,tone}:
        浅い,0,14,"23:40",info
        深い,14,22,"00:40",accent
        浅い,36,16,"02:10",info
        夢を見る,52,12,"03:15",success
        深い,64,10,"04:05",accent
        浅い,74,20,"04:45",info
        目が覚めた,94,6,"06:10",warning
    - kind: table
      rows[4]:
        - [3]: 日付,就寝,時間
        - [3]: 12/27,"23:40",6時間55分
        - [3]: 12/26,"00:10",6時間20分
        - [3]: 12/25,"23:05",7時間30分
    - kind: toggle
      text: めざまし 06:30
      on: true
    - kind: nav
      selected: 2
      items[3]{label,icon}:
        今日,☾
        記録,▦
        設定,⚙
~~~

A meditation timer with a calm picture, a very large remaining time, a length slider, a sound choice and a start button:

~~~toon
ui-mock:
  title: 瞑想タイマー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: しずかな時間
      actions[1]: ♪
    - kind: image
      art: ◯
      text: 息を吸って、ゆっくり吐く
    - kind: text
      text: "10:00"
      look: display
    - kind: slider
      text: 長さ（分）
      value: 10
    - kind: radio
      selected: 2
      items[4]: 無音,雨,波,鈴
    - kind: buttons
      items[2]{label,tone,mark}:
        ▶ はじめる,accent,cursor
        ↺ リセット,neutral,
    - kind: toast
      icon: ☾
      tone: info
      text: 終わりに鈴が1回鳴ります
~~~

A food diary that lists what was eaten by meal, with photo thumbnails and an add field:

~~~toon
ui-mock:
  title: 食事の記録一覧
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 12月28日（月）
      actions[2]: 📅,🔍
    - kind: segments
      selected: 1
      items[4]: 朝,昼,夜,間食
    - kind: rows
      items[3]{text,icon,note}:
        トーストと目玉焼き,🍞,"07:10"
        ヨーグルト,🥛,"07:15"
        コーヒー,☕,"07:20"
    - kind: gallery
      columns: 3
      items[3]{title,note,art,tone}:
        朝,3品,🍳,info
        昼,2品,🍱,success
        夜,未記録,🍽,neutral
    - kind: input
      leading: ＋
      text: 食べたものを書く
      trailing: 📷
    - kind: divider
      text: きのうの記録
    - kind: rows
      items[2]{text,icon,note}:
        焼き魚定食,🐟,夜
        みかん,🍊,間食
~~~

A habit tracker with a week grid of tinted cells, today's checklist and a streak count:

~~~toon
ui-mock:
  title: 習慣トラッカー
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 今日の習慣
      actions[1]: ＋
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [8]: 今週,月,火,水,木,金,土,日
        - [8]: ストレッチ,●,●,●,○,●,●,""
        - [8]: 読書,●,○,●,●,●,○,""
        - [8]: 水を飲む,●,●,●,●,●,●,""
        - [8]: 片づけ,○,●,○,●,○,●,""
      chosen[3]: r2c7,r4c7,r5c7
      tones[1]{cell,tone}:
        ●,success
    - kind: checklist
      items[4]{text,checked}:
        ストレッチ 5分,true
        読書 10ページ,false
        水を飲む,true
        机を片づける,true
    - kind: progress
      text: 今日 3 / 4
      value: 75
    - kind: chip
      text: 🔥 12日つづいています
    - kind: chip
      text: ⏰ 21時に知らせる
    - kind: nav
      selected: 1
      items[3]{label,icon}:
        今日,☑
        ふりかえり,▦
        設定,⚙
~~~

A diary page on a sticky note with the date, a row of mood keys with one chosen, the handwriting and a photo:

~~~toon
ui-mock:
  title: 日記の入力
  chrome: note
  parts[6]:
    - kind: text
      text: 12月28日（月）くもり
      look: heading
    - kind: cells
      look: keys
      rows[1]:
        - [4]: 😄 よい,😐 ふつう,🙁 いまいち,😴 ねむい
      chosen[1]: 😄 よい
    - kind: text
      text: 大掃除の一日目。窓をふいたら部屋が明るくなった。
    - kind: lines
      count: 4
    - kind: image
      art: 🪟
      text: ぴかぴかの窓
    - kind: text
      text: 328文字 ・ 下書きを保存しました
      look: muted
~~~

A pet care screen with the pet's card, today's care checklist and a timeline of who did what and what comes next:

~~~toon
ui-mock:
  title: ペットの世話当番
  chrome: phone
  theme: light
  parts[6]:
    - kind: appbar
      leading: ☰
      title: むぎ（柴・3歳）
      avatar: 🐕
      actions[1]: 🔔
    - kind: card
      title: 次の予定
      text: 夕方の散歩 17:00 ごろ
      note: 当番 はると
      action: 交代する
      tone: info
    - kind: checklist
      items[5]{text,checked}:
        朝ごはん,true
        朝の散歩,true
        水の交換,true
        夕方の散歩,false
        ブラッシング,false
    - kind: timeline
      items[5]{time,text,note,state}:
        "07:05",朝ごはんをあげた,母,done
        "07:40",朝の散歩 25分,父,done
        "12:10",水を替えた,はると,done
        "17:00",夕方の散歩,はると,now
        "20:00",ブラッシング,まだ決まっていない,todo
    - kind: toast
      icon: 🦴
      tone: success
      text: 水の交換を記録しました
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        今日,🐾
        記録,☰
        当番表,📅
        家族,웃
~~~

A plant care board with one card per plant, a soil moisture bar per pot and a reminder switch:

~~~toon
ui-mock:
  title: 植物の水やり
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: わたしの鉢
      actions[1]: 🔍
    - kind: select
      text: 置き場所
      items[2]: 窓ぎわ,すべての鉢
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        モンステラ,きょう水やり,🪴,warning
        サボテン,あと12日,🌵,success
        バジル,あと1日,🌿,info
        シクラメン,きょう水やり,🌸,warning
    - kind: bars
      items[4]{label,value,note,tone}:
        🪴 モンステラ,22,かわき気味,danger
        🌸 シクラメン,28,かわき気味,warning
        🌿 バジル,46,あと1日,info
        🌵 サボテン,70,あと12日,success
    - kind: toggle
      text: 朝8時に知らせる
      on: true
    - kind: buttons
      items[2]{label,tone,mark}:
        💧 水をあげた,accent,cursor
        あとで,neutral,
    - kind: fab
      icon: ＋
      label: 鉢を足す
      tone: accent
~~~

A stock board of made-up tickers with tabs, a price grid tinted by rise and fall, an intraday line and index tiles:

~~~toon
ui-mock:
  title: 株価ボード（架空の銘柄）
  chrome: window
  window_title: かぶ板 — お気に入り
  theme: dark
  parts[6]:
    - kind: tabs
      selected: 1
      items[4]: お気に入り,値上がり,値下がり,出来高
    - kind: stats
      items[3]{label,value}:
        みかん平均,"28,410"
        前日比,+0.42%
        出来高,12.6億株
    - kind: cells
      look: grid
      header: true
      rows[5]:
        - [4]: 銘柄,現在値,前日比,出来高
        - [4]: 9901 みかん電機,"1,248",▲ 12,82万
        - [4]: 9902 あおぞら食品,"3,015",▼ 40,31万
        - [4]: 9903 こもれび運輸,"862",▲ 3,120万
        - [4]: 9904 ひだまり薬局,"2,430",— 0,18万
      chosen[1]: 9901 みかん電機
      tones[3]{cell,tone}:
        ▲ 12,success
        ▲ 3,success
        ▼ 40,danger
    - kind: canvas
      text: 9901 みかん電機（きょうの動き）
      tone: info
      lines[6]:
        - "1260 |            ╭─╮"
        - "1250 |      ╭─╮  ╭╯ ╰╮       ╭──"
        - "1240 |  ╭───╯ ╰──╯    ╰─╮  ╭─╯"
        - "1230 |──╯                ╰──╯"
        - "     +------+------+------+-----"
        - "     9:00   11:30  12:30  15:00"
    - kind: segments
      selected: 1
      items[4]: 1日,1週,1か月,1年
    - kind: text
      text: 表示はすべて架空の見本です。20分おくれの値として描いています。
      look: muted
~~~

A currency converter with an amount field, a currency pair choice, a very large result, a rate table and a keypad of keys:

~~~toon
ui-mock:
  title: 為替レートの換算
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: 換算
      actions[1]: ↻
    - kind: select
      text: 通貨
      items[2]: 円 → ドル,手数料なし
    - kind: field
      label: 金額（円）
      text: "10,000"
      note: 1ドル = 150.00円（見本のレート）
    - kind: text
      text: 66.67 ドル
      look: display
    - kind: table
      rows[4]:
        - [3]: 通貨,1単位,前日比
        - [3]: ドル,150.00円,"+0.20"
        - [3]: ユーロ,165.00円,"-0.35"
        - [3]: ポンド,190.00円,"+0.10"
    - kind: cells
      look: keys
      rows[4]:
        - [4]: 7,8,9,⌫
        - [4]: 4,5,6,C
        - [4]: 1,2,3,⇅
        - [4]: 0,"00",.,換算
      tones[1]{cell,tone}:
        換算,accent
    - kind: text
      text: レートは架空の見本です
      look: muted
~~~

A policy list on a member site with a breadcrumb, one fold per policy, name-value lines for the open policy and pages:

~~~toon
ui-mock:
  title: 保険の契約一覧
  chrome: browser
  window_title: member.example.com/policies
  theme: light
  parts[7]:
    - kind: breadcrumb
      items[3]: マイページ,ご契約,一覧
    - kind: text
      text: ご契約の一覧（3件）
      look: heading
    - kind: accordion
      items[3]{text,open}:
        自動車のほけん ・ 契約中,true
        火災のほけん ・ 契約中,false
        旅行のほけん ・ 満了,false
    - kind: pairs
      items[5]{label,value,look}:
        証券番号,A-000-0000,
        保険期間,2027/03/31 まで（1年）,
        払込の方法,口座振替・月払い,muted
        次の払込日,2027/01/27,
        次の払込額,"4,980円",total
    - kind: toast
      icon: 🔔
      tone: warning
      text: 更新のご案内が1件あります
    - kind: buttons
      items[3]{label,tone,mark}:
        証券を表示,accent,
        住所の変更,neutral,
        問い合わせ,neutral,
    - kind: pagination
      count: 2
      selected: 1
~~~

A tax return wizard with numbered steps, form fields with one error, and back/next buttons:

~~~toon
ui-mock:
  title: 確定申告の入力ステップ
  chrome: browser
  window_title: shinkoku.example.com/input
  theme: light
  parts[8]:
    - kind: stepper
      selected: 2
      items[5]: 準備,収入,控除,確認,送信
    - kind: progress
      text: 入力の進み具合
      value: 40
    - kind: radio
      selected: 1
      items[3]: 給与,年金,そのほか
    - kind: field
      label: 支払金額（源泉徴収票の左上）
      text: "4,200,000"
      note: 円。カンマは自動で入ります
    - kind: field
      label: 源泉徴収税額
      text: 八万円
      note: 数字で入力してください
      invalid: true
    - kind: accordion
      items[2]{text,open}:
        源泉徴収票のどこを見る？,false
        入力を途中で保存するには,false
    - kind: toast
      icon: 💾
      tone: info
      text: 入力は自動で一時保存されます
    - kind: buttons
      items[3]{label,tone,mark}:
        ‹ 戻る,neutral,
        一時保存,neutral,
        次へ ›,accent,cursor
~~~

A donation dialog with preset amount keys, a once/monthly switch, a name field, an anonymity toggle and the total:

~~~toon
ui-mock:
  title: 寄付の申し込み
  chrome: dialog
  window_title: 図書館の本を増やす
  theme: light
  parts[8]:
    - kind: progress
      text: 目標 100万円のうち 64万円
      value: 64
    - kind: segments
      selected: 1
      items[2]: 今回だけ,毎月
    - kind: cells
      look: keys
      rows[1]:
        - [4]: "1,000円","3,000円","5,000円",金額を書く
      chosen[1]: "3,000円"
    - kind: field
      label: お名前（芳名帳にのせる名前）
      text: 山田 はな
      note: 30文字まで
    - kind: toggle
      text: 名前をのせない
      on: false
    - kind: checklist
      items[1]{text,checked}:
        受領証をメールで受け取る,true
    - kind: pairs
      items[2]{label,value,look}:
        絵本が2冊ふえます,今回だけ,muted
        寄付する金額,"3,000円",total
    - kind: buttons
      items[2]{label,tone,mark}:
        やめる,neutral,
        確認へ進む,accent,cursor
~~~

A property search with a place field, condition chips, sort pull-downs, result cards and pages:

~~~toon
ui-mock:
  title: 物件検索の結果
  chrome: browser
  window_title: sumai.example.com/search
  theme: light
  parts[9]:
    - kind: input
      leading: 🔍
      text: みどり町 徒歩10分
      trailing: ☰
    - kind: chip
      text: 1LDK
    - kind: chip
      text: 8万円まで
    - kind: chip
      text: 2階より上
    - kind: chip
      text: ＋ 条件
    - kind: select
      text: 並べかえ
      items[2]: 新着順,20件ずつ
    - kind: gallery
      columns: 2
      items[4]{title,note,art,tone}:
        "7.2万円 1LDK",みどり町 徒歩6分 築8年,🏢,info
        "7.8万円 1LDK",みどり町 徒歩9分 新築,🏠,success
        "6.9万円 1DK",さくら台 徒歩4分 築15年,🏢,neutral
        "8.0万円 2DK",みどり町 徒歩10分 築3年,🏘,neutral
    - kind: text
      text: 48件のうち 1〜20件
      look: muted
    - kind: pagination
      count: 3
      selected: 1
~~~

A job search on a phone with a keyword field, quick filters, job cards and a saved count:

~~~toon
ui-mock:
  title: 求人検索
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ☰
      title: しごとを探す
      actions[2]: ♡,🔔
    - kind: input
      leading: 🔍
      text: 事務 みどり市
      trailing: ⚙
    - kind: chip
      text: 週3日から
    - kind: chip
      text: 在宅あり
    - kind: chip
      text: 未経験可
    - kind: card
      title: 一般事務（みかん商事）
      text: 時給 1,300円 ・ みどり市 ・ 週3日から
      note: 新着 ・ 2時間前
      action: くわしく
      tone: info
    - kind: card
      title: 受付スタッフ（こもれび医院）
      text: 月給 21万円 ・ さくら台 ・ 土日休み
      note: あと3日で締切
      action: くわしく
      tone: warning
    - kind: nav
      selected: 1
      items[4]{label,icon}:
        探す,🔍
        保存,♡
        応募,✉
        自分,◯
~~~

A moving checklist split by time before the move, with steps, progress and folded notes:

~~~toon
ui-mock:
  title: 引っ越しのチェックリスト
  chrome: window
  window_title: 引っ越しノート
  theme: light
  parts[7]:
    - kind: stepper
      selected: 2
      items[4]: 1か月前,2週間前,前日,当日
    - kind: progress
      text: 2週間前のやること 3 / 6
      value: 50
    - kind: checklist
      items[6]{text,checked}:
        転出届を出す,true
        電気・ガス・水道に連絡,true
        郵便の転送を申し込む,true
        ネット回線の移転,false
        段ボールを受け取る,false
        粗大ごみを予約,false
    - kind: divider
      text: メモ
    - kind: accordion
      items[3]{text,open}:
        役所でいるもの,true
        新居の採寸,false
        業者の見積もり,false
    - kind: stats
      items[3]{label,value}:
        引っ越しまで,12日
        箱,"8 / 30"
        見積もり,3社
    - kind: buttons
      items[2]{label,tone,mark}:
        ＋ やることを足す,accent,
        🖨 印刷,neutral,
~~~

A family locator with a small line-drawn map, a timeline of the day's arrivals, an arrival notice switch and a call button:

~~~toon
ui-mock:
  title: 子どもの見守り
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ‹
      title: はるとのいま
      avatar: は
      actions[1]: ⚙
    - kind: image
      lines[5]:
        - [4]: 0,60,160,60
        - [4]: 0,24,160,24
        - [4]: 48,0,48,80
        - [4]: 120,0,120,80
        - [8]: 20,60,48,60,48,24,104,24
      dots[3]:
        - [3]: 20,60,4
        - [3]: 104,24,7
        - [3]: 120,24,4
      labels[5]{x,y,text}:
        20,71,学校
        92,70,公園
        20,10,いえ
        134,12,塾
        100,38,はると
      text: いまの場所 ・ 2分前
    - kind: timeline
      items[4]{time,text,note,state}:
        "07:48",いえを出ました,,done
        "08:05",学校に着きました,,done
        "15:32",学校を出ました,塾へ向かっています,now
        "16:00",塾に着く予定,,todo
    - kind: toggle
      text: 塾に着いたら知らせる
      on: true
    - kind: progress
      text: 端末の電池
      value: 68
    - kind: buttons
      items[2]{label,tone,mark}:
        📞 電話する,accent,
        💬 メッセージ,neutral,
    - kind: toast
      icon: 📍
      tone: success
      text: 塾の近くにいます
~~~

A rain radar with a cloud map, a row of time slots with one chosen, a layer switch and a rain notice:

~~~toon
ui-mock:
  title: 雨雲レーダー
  chrome: phone
  theme: dark
  parts[7]:
    - kind: appbar
      leading: ‹
      title: みどり市の雨雲
      actions[2]: ◎,▦
    - kind: segments
      selected: 1
      items[3]: 雨,雷,風
    - kind: canvas
      text: "15:40 の予想"
      tone: info
      lines[8]:
        - "  ░░░▒▒▒░░            ·   北"
        - " ░░▒▒▓▓▓▒▒░░               ↑"
        - "░░▒▒▓▓██▓▓▒▒░░    ~~~~~"
        - " ░▒▒▓▓██▓▓▒░░   ~~ 湾 ~~"
        - "  ░░▒▒▓▓▒▒░  ◎ いま ~~~"
        - "    ░░▒▒░░  ───┬───"
        - "      ░░       │ 駅"
        - "弱 ░ ▒ ▓ █ 強"
    - kind: cells
      rows[1]:
        - [7]: "15:00","15:10","15:20","15:30","15:40","15:50","16:00"
      chosen[1]: "15:40"
      tones[2]{cell,tone}:
        "15:50",warning
        "16:00",warning
    - kind: buttons
      items[3]{label,tone,mark}:
        ⏮,neutral,
        ▶,accent,cursor
        ⏭,neutral,
    - kind: chip
      text: ☔ 10分後に降りはじめ
    - kind: toast
      icon: ☔
      tone: warning
      text: 15:50 ごろから 30分ほど強い雨
~~~

A live score screen of made-up teams with a very large score, an inning grid, a line-drawn diamond beside the count and play-by-play bubbles:

~~~toon
ui-mock:
  title: 試合速報（架空のチーム）
  chrome: phone
  theme: dark
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 7回ウラ 進行中
      actions[2]: 🔔,↻
    - kind: text
      text: 3 － 4
      look: display
    - kind: text
      text: みかんスターズ － あおぞらウェーブ（7回ウラ 2アウト）
      look: muted
    - kind: tabs
      selected: 1
      items[3]: 速報,スコア,成績
    - kind: cells
      look: grid
      header: true
      rows[3]:
        - [9]: チーム,1,2,3,4,5,6,7,計
        - [9]: みかん,0,1,0,2,0,0,0,3
        - [9]: あおぞら,1,0,0,0,2,0,1,4
      chosen[1]: r3c8
    - kind: columns
      items[2]:
        - title: 走者 一・三塁
          wide: true
          parts[1]:
            - kind: image
              lines[1]:
                - [10]: 40,0,80,40,40,80,0,40,40,0
              dots[2]:
                - [3]: 80,40,6
                - [3]: 0,40,6
              labels[4]{x,y,text}:
                40,-10,本
                96,40,一
                40,90,二
                -16,40,三
        - title: カウント
          parts[1]:
            - kind: cells
              rows[3]:
                - [4]: B,●,●,○
                - [4]: S,●,○,""
                - [4]: O,●,●,""
              tones[3]{cell,tone}:
                r1c2,success
                r1c3,success
                r2c2,warning
    - kind: bubble
      text: 4番 木下、レフト前へ！ 三塁走者がかえって勝ち越し
      side: left
      tone: success
      reaction: 🎉
    - kind: bubble
      text: 3番 大野は空振り三振で2アウト
      side: left
~~~

A high-score board on a game handheld with a mode tab, the top five and the player's own rank:

~~~toon
ui-mock:
  title: ゲームのランキング（携帯ゲーム機）
  chrome: handheld
  theme: dark
  parts[6]:
    - kind: text
      text: 🏆 ほしあつめ ランキング
      look: heading
    - kind: tabs
      selected: 2
      items[3]: きょう,今週,ぜんぶ
    - kind: table
      rows[6]:
        - [3]: 順位,なまえ,スコア
        - [3]: 👑 1,SORA,"98,400"
        - [3]: "2",MIKAN,"91,250"
        - [3]: "3",KUMA,"88,010"
        - [3]: "4",HANA,"76,300"
        - [3]: "5",YUKI,"70,120"
    - kind: divider
      text: あなた
    - kind: card
      title: 27位 PLAYER1
      text: スコア 41,800 ・ あと 1,200 で 26位
      tone: accent
    - kind: text
      text: Ⓐ もういちど　Ⓑ もどる
      look: muted
~~~

A fishing log with a catch photo, totals, a table of catches, a spot pull-down and a line-drawn tide curve:

~~~toon
ui-mock:
  title: 釣果の記録
  chrome: phone
  theme: light
  parts[7]:
    - kind: appbar
      leading: ☰
      title: 釣りノート
      actions[2]: 🔍,📅
    - kind: image
      art: 🐟
      text: アジ 24cm ・ みなと堤防
    - kind: stats
      items[3]{label,value}:
        きょう,5匹
        最大,24cm
        今月,31匹
    - kind: select
      text: 場所と潮
      items[2]: みなと堤防,中潮
    - kind: table
      rows[5]:
        - [4]: 時刻,魚,大きさ,しかけ
        - [4]: "05:40",アジ,24cm,サビキ
        - [4]: "06:05",アジ,19cm,サビキ
        - [4]: "06:30",イワシ,14cm,サビキ
        - [4]: "07:10",カサゴ,18cm,ぶっこみ
    - kind: image
      lines[2]:
        - [4]: 0,0,180,0
        - [26]: 0,30,15,45,30,50,45,45,60,30,75,15,90,10,105,15,120,30,135,45,150,50,165,45,180,30
      dots[1]:
        - [3]: 75,15,5
      labels[6]{x,y,text}:
        30,60,満ち
        150,60,満ち
        114,4,引き
        62,4,いま
        30,-8,3時
        150,-8,15時
      text: 潮の動き（● がいま 7時半）
    - kind: fab
      icon: ＋
      label: 釣れた
      tone: accent
~~~

A neighbourhood circular on a phone with the notice, an attachment, a seen-by list and a reply choice:

~~~toon
ui-mock:
  title: 町内会の回覧板
  chrome: phone
  theme: light
  parts[8]:
    - kind: appbar
      leading: ‹
      title: 回覧 12月号
      actions[1]: 📎
    - kind: card
      title: 年末のごみ収集について
      text: 燃やすごみは 12/30（水）が最終です。年始は 1/4（月）から。
      note: みどり町3丁目町内会 ・ 12/20
      tone: info
    - kind: image
      art: 📄
      text: 収集日の表.pdf（見本）
    - kind: divider
      text: 3班の回覧 4 / 6 軒
    - kind: checklist
      items[6]{text,checked}:
        1 山田,true
        2 佐藤,true
        3 鈴木,true
        4 高橋,true
        5 田中,false
        6 伊藤,false
    - kind: radio
      selected: 1
      items[3]: 見ました,質問あり,不在
    - kind: field
      label: ひとこと（任意）
      text: 了解しました
    - kind: buttons
      items[2]{label,tone,mark}:
        👀 見ました,accent,cursor
        次の家へ回す,neutral,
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

The Pages capture lane checks [the fixture](../tests/fixtures/permission-check-ui-mock.toon),
a window with every part kind and long text, and a note, at 320, 360, 600 and
1280 px in both themes, for horizontal overflow, for the absence of real controls
and for the note's text contrast.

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
with a rule above a total and `~value~` for a struck one, a timeline `✓ 09:10 text`, bars `label ▕░░████░░▏ note`, a barcode a few stripes round 見本, and columns stand side by side with `│` between
them (one after another when they need more than 96 cells). A label on line art takes the place of the dots under it. Inside a card board, a frame, a bento card or a
hub centre the mock draws the same way, without repeating its title.
The box is measured in terminal cells, so an emoji such as 🖼 counts as two cells and the right
edge stays straight in a terminal that draws emoji wide.
