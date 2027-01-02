# Grouped card diagrams

The existing typed figure contract (`ascii-artist-figure/1`, kind `diagram`)
now accepts `layout: "cards"`. It uses the same DAG validator and, for
ungrouped input without explicit rows, the same topological layers as the text
diagram. It is an in-memory static HTML view with the existing escaped card
markup, not a new graph engine or a GitHub state collector.

~~~python
from ascii_artist import diagram, to_dict, make_figure, figure_markdown

d = diagram(["Input", "Yes", "No"], [("Input", "Yes"), ("Input", "No")])
print(figure_markdown(make_figure("diagram", title="Decision",
                                layout="cards", **to_dict(d))))
~~~

- `nodes`: 1–64 unique IDs, labels, optional `note`, `icon` (up to 16
  characters, plain escaped text), and `tone` (neutral, accent, info, success,
  warning, danger). A node with `rows` is a group and can contain other nodes.
- `rows`: list of rows, each a list of node IDs. Explicit root rows are
  required for groups. Each node is placed exactly once; up to six group levels.
  Grid columns stack responsively on narrow screens.
- `edges`: up to 256 explicit source/target pairs, with an optional relation
  label. Endpoints must exist; exact duplicate triples, graph cycles, containment
  cycles, repeated and missing placements are rejected. Different labels between
  the same endpoints are retained.
- A directed arrow at each target names the source and relation. This intentionally
  uses local labelled arrows, not long, automatically routed lines between grid
  positions. Group containment, row order and colors never imply edges, state or
  execution. Identical display labels are disambiguated by node ID.
- Existing `layered` and `adjacency` text diagrams and the original linear
  `flow` kind retain their separate semantics. Cyclic graphs remain the
  responsibility of ONTO/DRAgoWing; no Mermaid renderer is introduced.

~~~sh
python -S ascii_artist.py figure tests/fixtures/grouped-diagram.toon --input-format toon --to html
python -S ascii_artist.py figure tests/fixtures/branch-diagram.toon --input-format toon --to markdown
python -S ascii_artist.py figure tests/fixtures/grouped-diagram.toon --input-format toon --to json
~~~

Both examples are **illustrative architecture/target diagrams**, not live
observations of CI. The existing `ascii-figure` fence and
`figure_fence_html` callback carry the data without a new Markdown fence.
HTML fragments use bounded inline styles and inherit the host palette when
available; no script, new stylesheet asset, external icon or runtime
dependency is required.

Regression checks cover branching, nested/unequal groups, explicit relation
identity, absence of phantom edges, escaping, invalid inputs, bounds, CLI
and the existing fence round trip. The existing Chromium capture lane checks
both examples at 320 and 1280 px in both themes; its trace captures the DOM
checks without expanding the published screenshot manifest.

## Numbered steps with outcome branches

A card or group may additionally specify `step` as an integer from 1 to 999.
The same card renderer places a circular numeric marker to the left of its
label and note; the accessible label includes the number. Unnumbered cards
retain their original presentation. The caller supplies each number (including
when using independent numbering within groups); numbers do not create edges,
reorder rows, infer current/completed state, or implement task management.
Use existing `tone` on unnumbered outcome cards and explicit DAG edges to
connect the final step to those outcomes. See
[`tests/fixtures/lifecycle-diagram.toon`](../tests/fixtures/lifecycle-diagram.toon), an
illustrative five-step lifecycle with two outcomes. Existing CLI, Markdown
fence, validation and responsive layout are unchanged. Narrow rows may stack.

~~~sh
python -S ascii_artist.py figure tests/fixtures/lifecycle-diagram.toon --input-format toon --to markdown
~~~

## Adjacent-row connectors, compact cards and comparisons

Set `connections: "lines"` to draw static SVG connectors in the spaces between
rows of the existing responsive card grid. The renderer draws **only explicit
edges** for simple adjacent-row cases: one-to-many, many-to-one, or independent
matching columns (up to four cards in either row). Edges may have `style`
(solid/dashed) and an allowlisted `tone`. Mixed styles on shared segments,
nonadjacent/cross-group relations, crossing or labelled edges fall back to
source-named local arrows; arbitrary routing is deliberately not implemented.
At narrow container widths (<40rem), or if container queries are unavailable,
the same local arrows remain visible. At wider widths they remain in the DOM
and accessibility tree while SVG is decorative. No edges are derived from
containment, parallel position, or a comparison panel.

`appearance: "tinted"` adds a tint using the existing tone palette;
`appearance: "compact"` uses the same title/note markup with unboxed
leaf cards and a left icon. Optional `caption` states the basis or limitation
of the illustration. Default presentation is unchanged. The inline style is
scoped to the card diagram's named container; no JS or external assets.

Examples (all illustrative):
- `tests/fixtures/handoff-lines.toon` fan-in/fan-out/fan-in
- `tests/fixtures/parallel-lanes.toon` three lanes and dashed convergence
- `tests/fixtures/mutation-comparison.toon` independent before/after groups
- `tests/fixtures/batch-comparison.toon` four independent paths versus shared input
- `tests/fixtures/compact-roles.toon` icon-led compact explanation
- `tests/fixtures/evidence-reuse.toon` illustrative three-way evidence selection and merge
- `tests/fixtures/snapshot-transfer.toon` illustrative three-state transfer panels and verification

The wide connector ends in a directional head at the target. A shared fan-in
segment has one head, not a separate invented edge. The named local arrows
remain the accessible and narrow-screen representation. Snapshot panels are
structural stages only: graph geometry and colored graph changes belong to
DRAgoWing/ONTO; proportional bars to DRAgoWing; cards with numeric metrics and
the host theme to PySaiyanWeBoo. Compose those through the existing Markdown
fences, not a second graph or chart renderer here.

The existing Chromium lane checks the wide SVG endpoints against the actual
card centers and vertical boundaries, mobile fallback and no viewport overflow.
No change to the Markdown fence, CLI, dependency list or screenshot manifest.

### ラベル付きの隣接行の接続

`connections="lines"` の既存経路において、対象カードへの入力が1辺だけの場合は
ラベル付きの単純な隣接行間（分岐・同列対応）も接続線を描く。広い表示では辺ラベルを
対象カードの先頭に表示し、狭い表示では元の「出発元 · ラベル ↓」を表示する。
複数の辺が同じカードに入るラベル付き合流、交差、非隣接行、グループ間は
既存の明示的なローカル矢印へフォールバックする。関係の推論や新しいグラフエンジンは追加しない。

## Column headings, empty boxes and horizontal connectors

Rows that share columns (a comparison matrix) state their headings once
with `columns: ["Node", "Browser"]` (1–8 labels); the heading row is drawn
above the root rows and as a `Node | Browser` line in the terminal
projection. With `columns` present, a cell group may carry an empty
`label` instead of repeating its column heading in every row.

A leaf node with `empty: true` is a real empty box: dashed, at least one
card tall, labelled only when the author gave it a label, and written as
`(empty)` in the terminal projection. It takes no `rows`, `step` or
`density`.

With `connections: "lines"`, an explicit edge whose endpoints sit in the
subtrees of two different cells of one row (2–4 cells) is also drawn as
one long horizontal line across that row at wide container widths, with
the named local arrow kept for narrow widths and the accessibility tree,
exactly like the adjacent-row connectors. Within-cell, labelled fan-in
and other relations keep the local arrows. See
`tests/fixtures/comparison-columns.toon`.

## Terminal (text and ANSI)

`figure_text(spec)` writes a card diagram as a nested list: the title, then the rows
in order with a blank line between rows, and a group's rows indented three spaces under
it. Above each card, as in HTML, every incoming edge is written as `source · label ↓`
(`⇣` when dashed); the card line is `step. icon label` and its note is indented below.
Two cards with the same label are told apart by `[id]`, as in HTML. `connections`
and `appearance` change only the HTML. With `color=True` the card and edge lines are
drawn in their tones.
