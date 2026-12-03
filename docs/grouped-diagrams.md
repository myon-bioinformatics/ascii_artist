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
python -S ascii_artist.py figure examples/grouped-diagram.json --to html
python -S ascii_artist.py figure examples/branch-diagram.json --to markdown
python -S ascii_artist.py figure examples/grouped-diagram.json --to json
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
[`examples/lifecycle-diagram.json`](../examples/lifecycle-diagram.json), an
illustrative five-step lifecycle with two outcomes. Existing CLI, Markdown
fence, validation and responsive layout are unchanged. Narrow rows may stack.

~~~sh
python -S ascii_artist.py figure examples/lifecycle-diagram.json --to markdown
~~~
