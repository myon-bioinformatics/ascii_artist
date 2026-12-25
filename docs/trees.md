# Trees

`tree` is a typed figure kind (`ascii-artist-figure/1`) for role trees and file
trees: nested nodes, each with a label and an optional tag pill, tone, note and
icon. Branches are CSS border lines, and the HTML is nested `<ul>` lists, so the
text still reads as a nested bulleted list without styles. Every node is always
shown; nothing folds, and there is no script, animation or transition. Like every
kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope and as a `toon` fence
named `tree`.

~~~toon
tree:
  title: 役割の木（投稿の主張）
  nodes[3]:
    - tag: Sonnet
      tone: danger
      label: メインのセッション
      note: コードを書く
      children[3]{tag,tone,label,note}:
        Haiku,info,search,リポジトリの地図
        Haiku,info,grep,呼び出し箇所
        Haiku,info,docs,APIリファレンス
    - tag: Opus
      tone: accent
      label: 助言役（必要なときだけ）
      note: 計画の確定前／同じエラー2回／完了の前
    - tag: JEV
      tone: success
      label: 分岐の振り分け
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title (also the tree's accessible name). |
| `nodes` | One or more top-level nodes. |
| `caption` | Optional line under the figure. |
| `layout` | `list` (default) or `branches`. |

`layout: branches` draws the title as the hub, each top-level node as a coloured
category on one trunk, and its children as icon chips (icon above label) that wrap
in rows, like an ecosystem map. A top-level node may take a `tone` without a `tag`
there; it colours the category. It is still the same nested list, so the reading
order, `figure_text` and the screen-reader view do not change.

~~~toon
tree:
  title: 道具の地図
  layout: branches
  nodes[2]:
    - label: 書く
      tone: info
      children[2]{icon,label}:
        📝,Markdown
        🧾,TOON
    - label: 描く
      tone: accent
      children[2]{icon,label}:
        🔤,ascii_artist
        📈,DRAgoWing
~~~

Each node has:

| Field | Meaning |
| --- | --- |
| `label` | Required node text. |
| `tag` | Optional coloured pill before the label. For a file tree use `dir` or `file`. |
| `tone` | Pill colour: `neutral` (default), `accent`, `info`, `success`, `warning` or `danger`. Needs a `tag`. |
| `note` | Optional muted text after the label. |
| `icon` | Optional decorative glyph (one or two characters, hidden from screen readers). |
| `children` | Optional list of nodes; the tree is at most 6 levels deep and 128 nodes in total. |

The output is a nested HTML list, not an interactive tree widget. List semantics
remain explicit when CSS hides the default bullet markers. An empty TOON
cell (or an empty `children` list) means the field is not set. Unknown fields raise
`ValueError`. The Pages capture lane checks
[the role tree fixture](../tests/fixtures/model-roles-tree.toon) and a six-level
file tree at 320, 360, 600 and 1280 px for horizontal overflow.
