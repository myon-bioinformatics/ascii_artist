# Strip diagrams

The typed figure contract (`ascii-artist-figure/1`, kind `diagram`) accepts
`layout: "strip"` for a small left-to-right flow: each row in `rows` is one
stage, stages run left to right, and the nodes of one stage stack as parallel
items. It is a static HTML view of explicit stages, not a graph router; no
script, animation or transition is emitted.

~~~toon
diagram:
  title: 事前判定
  layout: strip
  nodes[4]{id,label,tone,icon,shape}:
    q,依頼,neutral,,
    j,判定,warning,,decision
    m,本処理,success,🤖,
    x,却下,danger,■,
  rows[3]:
    - [1]: q
    - [1]: j
    - [2]: m,x
  edges[3]{source,target,label}:
    q,j,依頼
    j,m,通す
    j,x,止める
~~~

- Shared with `layout: "cards"`: node `id`, `label`, `note`, `tone`, `icon`; edge
  `label`, `style` (solid, dashed), `tone`; `caption`. `rows` is required and every
  node is placed exactly once. Groups, `step`, `connections` and `appearance` are
  not part of a strip. `edges` may be omitted.
- Strip only (any other layout rejects them):
  - node `shape`: `decision` (diamond), `barrier` (dashed wall) or `meter`;
  - node `value`: integer 0–100 (%), required for `meter` and rejected otherwise;
  - edge `return` (bool): the target stage may be the same or an earlier one;
  - edge `limit` (integer 1–99, in times): only on a return edge;
  - edge `skip` (bool): the target is two or more stages later.
- An edge without `return` or `skip` must reach the next stage. Forward and
  skip edges keep the canonical DAG check. An empty string (an empty TOON table
  cell) means the same as an omitted field.
- One arrow sits between neighbouring stages; it shows the first labelled edge
  between them, and its style and tone. Return and skip edges are listed below
  as pills (`↺ 再試行 · 上限 2回`, `↷ 確認不要なものは直接`). Every edge is named in the
  group's `aria-label` as `A → B（label）`.
- A meter is `role="meter"` with `aria-valuenow` and a fixed-width bar.
- Below a container width of 14rem the stages stack vertically and the arrows
  point down.

The 12 diagrams in [`tests/fixtures/agent-pattern-board.toon`](../tests/fixtures/agent-pattern-board.toon)
are the regression input; the existing Chromium lane checks them at 320 and
1280 px in both themes without adding screenshots.

## Extras: meter threshold, chip, active/chosen, boxes, items

All of these are optional, strip-only, and add their CSS only when used, so a strip
that does not use them renders the same bytes as before. An empty string (an empty
TOON table cell) means the same as an omitted field.

- Meter nodes: `threshold` (integer 0–100, in %) draws a fixed tick on the bar, and
  `display` (up to 40 characters) replaces the `NN%` text, for example `0.64 split`.
  The author writes the text; the figure never computes a score or a verdict. Both
  are rejected on other shapes. With `display` the meter gets `aria-valuetext`, and
  the `aria-label` names the threshold.
- `shape: chip`: a small pill for a packet or token.
- `active: true` (thick border, `▶`) and `chosen: true` (double border, `✓`) are static
  emphasis for "running now" and "picked". They are exclusive, each carries a
  visually hidden text for assistive technology, and neither implies progress.
- `items` (1–8 texts of up to 80 characters): a short list inside a node, each line
  shown after `◇`. Not for meter nodes.
- `boxes` (top level, 1–16 of `{label,tone,members}`): a dashed frame around nodes
  of one stage; chips wrap inside it. Members must share one stage, and a node is in
  at most one box. The frame sits where its first member is, members in stage order.

[`tests/fixtures/strip-extras.toon`](../tests/fixtures/strip-extras.toon) uses all of
them; the Chromium lane checks it at 320, 360 and 1280 px.

## Terminal (text and ANSI)

`figure_text(spec)` writes the title, then each stage's nodes one per line, with an
arrow line between stages: `↓` (`⇣` for a dashed edge) and the same edge label the
HTML arrow shows. A box is a `┌ label` … `└` bracket whose member lines start with
`│ `. The marks are the HTML's: `▶` active, `✓` chosen, `◇` decision, `▧` barrier and
`(…)` for a chip. A meter adds its shown text (`display` or `NN%`) and a 20-cell bar,
with `┃` at the threshold and `（しきい値 NN%）` after it. Items are indented `◇` lines,
and return and skip edges follow as `↺` and `↷` lines. With `color=True` each node,
box, arrow and rail is drawn in its tone; without colour the text is the same. A strip
inside a card board, a frame, a terminal or a bento card draws the same way, without
repeating its title.
