# Algorithm frames

`algorithm` is a typed figure kind (`ascii-artist-figure/1`) for pseudocode: a box
with an optional input line and output line, then numbered lines in a monospace
face, each indented 0 to 4 levels. A line marked `hot` is bold with a bar and a
tint, a still highlight that never moves or fades (its text is wrapped in
`<mark>`). Line numbers are automatic. Long lines wrap inside the box. There is no
script, animation or transition. Like every kind in `FIGURE_KINDS`, it works as an
`ascii-figure` envelope and as a `toon` fence named `algorithm`. It is on its own:
it is not a body for [still frames](still-frames.md), `compare` or `terminal`.

~~~toon
algorithm:
  title: Propose–Probe–Compose（投稿の図の再構成）
  input: 現在のハーネス H、タスク T
  output: 改良したハーネス H'
  lines[6]{indent,text,mark}:
    0,H の編集案を出す（Propose）,
    0,各案で T を実行して比べる（Probe）,hot
    1,実行の差を証拠にする,
    0,差から H' を組み立てる（Compose）,
    0,採用した H' と学びを記録する,
    0,H' を返す,
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `lines` | 1 to 40 lines. |
| `input` | Optional line above the numbered lines, shown as `入力:`. |
| `output` | Optional line shown as `出力:` after the input. |
| `caption` | Optional line under the figure. |

Each line has:

| Field | Meaning |
| --- | --- |
| `text` | Required one-line text (up to 240 characters). |
| `indent` | Integer 0 to 4, defaults to 0. Each level indents the text by 1.4em. |
| `mark` | Empty (default) or `hot`. Anything else raises `ValueError`. |

The list is an ordered list (`role="list"`); the visible numbers come from a CSS
counter and are hidden from screen readers, which already hear the list order.
The `--i` custom property on each line holds its indent. An empty TOON cell means
the field is not set, so a trailing empty `mark` cell is fine. Cells that contain
`:` need double quotes in TOON. Unknown fields raise `ValueError`. The text is
pseudocode to read, not code that runs. The Pages capture lane checks
[the Propose–Probe–Compose fixture](../tests/fixtures/propose-probe-compose-algorithm.toon)
and a 40-line box with very long lines at 320, 360, 600 and 1280 px, in both
themes, for horizontal overflow.
