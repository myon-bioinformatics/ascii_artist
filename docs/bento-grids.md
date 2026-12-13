# Bento grids

`bento` is a typed figure kind (`ascii-artist-figure/1`) for a grid of cards of
different sizes. Each card spans `col_span` columns and `row_span` rows, and CSS Grid
places the cards in their given order with automatic row flow
(`grid-auto-flow: row`). There is no `grid-template-areas` string: only the integer
spans reach the CSS, as custom properties on each card
(`<li style="--cs:2;--rs:1">`), so no free text is ever written into a style. A
layout that spans cannot express (an L shape, say) is out of scope. The size of a
card carries no meaning; the DOM order is the reading order. Each card has its
`label` as an `h5` heading and an optional body figure. A container query switches
to the narrow column count below 40rem; there is no script, animation or
transition. Like every kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope
and as a `toon` fence named `bento`. It is also a [still frames](still-frames.md) body,
which is how to show the layout at several widths side by side.

~~~toon
bento:
  title: 幅ごとのベント格子（投稿の配置を再構成）
  columns: 4
  cards[9]{id,label,tone,col_span,row_span}:
    stats,stats,neutral,1,1
    about,about,neutral,1,1
    hero,hero,accent,2,1
    media,media,neutral,1,2
    feat,feat,neutral,2,1
    feed,feed,neutral,1,2
    promo,promo,neutral,2,1
    tasks,tasks,neutral,1,1
    card,card,info,1,1
  narrow:
    columns: 2
~~~

A card with a body, as an envelope:

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "bento",
  "data": {
    "title": "中身のあるカード",
    "columns": 3,
    "cards": [
      {"id": "tasks", "label": "tasks", "row_span": 2, "body": {"checklist": {"sections": [
        {"heading": "今日", "items": [
          {"label": "見直す", "state": "done"}, {"label": "出す", "state": "todo"}]}]}}},
      {"id": "feat", "label": "feat", "col_span": 2, "body": {"ui-mock": {"chrome": "plain",
        "parts": [{"kind": "chip", "text": "ON"}]}}},
      {"id": "mask", "label": "mask", "col_span": 2, "body": {"bits": {"rows": [
        {"label": "mask", "cells": [{"text": "255"}, {"text": "255"}, {"text": "255"}, {"text": "0"}]}]}}}
    ]
  }
}
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `columns` | 1 to 6 columns when wide (default 4). |
| `cards` | 1 to 16 cards, placed in this order. |
| `narrow` | Optional `{columns}`: 1 or 2 columns (never more than `columns`) below 40rem. Without it the narrow layout is one column and both spans are ignored. With 2 narrow columns, a wider card spans both and `row_span` is kept. |

Each card has:

| Field | Meaning |
| --- | --- |
| `id` | Required, unique. Written as `data-bento-card`. |
| `label` | Required heading text. |
| `tone` | One of the six shared tones (default `neutral`); it colours the top border only. |
| `col_span` | 1 to `columns` (default 1). |
| `row_span` | 1 to 3 (default 1). |
| `body` | Optional object with exactly one of `diagram` (strip layout only), `checklist`, `ui-mock` ([UI mocks](ui-mocks.md)) or `bits`. Its title defaults to the card label; a body titled like its card keeps the title for screen readers only. |

More than 16 cards, 7 columns, a `col_span` over `columns`, a `row_span` of 4, a
duplicate `id`, any other body kind and unknown fields (such as an `areas` string)
raise `ValueError`. An empty TOON cell means the field is not set. Automatic row
flow keeps the given order, so it can leave a gap where a tall card stands next to
a card that is too wide for the rest of the row; reorder the cards to close it.
The Pages capture lane checks [the fixture](../tests/fixtures/responsive-bento-grid.json)
and a six-column grid with every body kind and long text at 320, 360, 600 and
1280 px, in both themes, for horizontal overflow, for the spans when wide, for the
narrow columns and for the DOM order.
