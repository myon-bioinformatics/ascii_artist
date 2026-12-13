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
  - node `value`: integer 0–100, required for `meter` and rejected otherwise;
  - edge `return` (bool): the target stage may be the same or an earlier one;
  - edge `limit` (integer 1–99): only on a return edge;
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

The 12 diagrams in [`tests/fixtures/agent-pattern-board.json`](../tests/fixtures/agent-pattern-board.json)
are the regression input; the existing Chromium lane checks them at 320 and
1280 px in both themes without adding screenshots.
