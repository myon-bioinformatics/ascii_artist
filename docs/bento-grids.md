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
The Pages capture lane checks [the fixture](../tests/fixtures/responsive-bento-grid.toon)
and a six-column grid with every body kind and long text at 320, 360, 600 and
1280 px, in both themes, for horizontal overflow, for the spans when wide, for the
narrow columns and for the DOM order.

## Hub layout

`layout: hub` turns a bento into a centre figure surrounded by numbered cards. It
is a layout of `bento`, not a kind of its own. When wide, the grid has three columns
(the middle one twice as wide): the cards fill the top row, then the left column,
then the right column, then the bottom row, always in that order and in the given
card order. The top and bottom rows each take up to 3 cards (a quarter of the
cards, rounded down), the left column takes the larger half of the rest, and the
centre spans the side rows. Below 40rem the centre comes first, full width, with
the cards in two columns under it, and in one column below 20rem. The DOM order is
the centre, then the cards in their given order, so a screen reader hears them in
that order whatever their position; only integer rows and columns
(`--r`, `--c`) reach the CSS.

~~~toon
bento:
  title: 道具カードが端末を囲む（投稿の配置を再構成）
  layout: hub
  center:
    terminal:
      title: ~/studio · zsh
      command: agent rebuild ./target.bin
  cards[6]{id,number,label,tag,tone,done}:
    rea,"01",REA,CORE,accent,true
    ghidra,"02",Ghidra,BINARY,neutral,true
    ghidramcp,"03",GhidraMCP,BINARY,neutral,false
    jadx,"05",jadx,MOBILE & APPS,neutral,false
    frida,"07",Frida,MOBILE & APPS,neutral,false
    angr,"12",angr,BINARY,neutral,false
~~~

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "bento",
  "data": {
    "title": "役割が図を囲む",
    "layout": "hub",
    "center": {"tree": {"nodes": [{"label": "まとめ役", "children": [{"label": "調べ役"}, {"label": "書き役"}]}]}},
    "cards": [
      {"id": "plan", "number": "1", "label": "計画", "tag": "PLAN", "done": true},
      {"id": "search", "number": "2", "label": "調査", "tag": "SEARCH", "href": "https://example.com/search"},
      {"id": "write", "number": "3", "label": "実装", "tag": "BUILD", "tone": "accent"},
      {"id": "check", "number": "4", "label": "確認", "tag": "CHECK", "tone": "success"}
    ]
  }
}
~~~

| Field | Meaning |
| --- | --- |
| `layout` | `grid` (default; an empty TOON cell means the default) or `hub`. |
| `center` | Required with `hub` (and only then): an object with exactly one of `terminal`, `diagram` (strip layout only), `tree` or `ui-mock`. Its title defaults to the figure title, kept for screen readers only when they match. |
| `cards` | 2 to 24 cards. |

A hub card has `id` (required, unique), `label` (required), and optionally `number`
(display text of up to 3 characters in a round badge, such as `01`; it is not
renumbered or sorted), `tag` (a small muted line), `tone` (the left border and the
badge ring), `done` (`true` adds ✓, read as 完了) and `href` (absolute HTTPS only,
as in a card board; the label becomes a link). `columns`, `narrow` and the grid card
fields (`col_span`, `row_span`, `body`) are not used with `hub` and raise
`ValueError`, as do 1 or 25 cards, a duplicate `id`, a `http` link, a centre of any
other kind (so no hub, card board, panel or frames inside) and unknown fields. TOON
reads `12` as a number, so quote numbers such as `"12"`; `number` must be text.
The Pages capture lane checks [the fixture](../tests/fixtures/toolchain-hub-bento.toon)
and a 24-card hub with a UI mock centre, links and long text at 320, 360, 600 and
1280 px, in both themes, for horizontal overflow, for cards above, beside and
below the centre when wide, for the centre first when narrow, for the DOM order
and for the tag contrast.

## Terminal (text and ANSI)

`figure_text(spec)` writes a grid's cards in reading order: a blank line, the card's
label (in its tone with `color=True`) and its body indented three spaces below, drawn
by the body kind's own renderer. A body titled like its card does not repeat the
title. `col_span`, `row_span` and the column counts only size the HTML grid and carry
no meaning, so the text leaves them out and stacks the cards. A hub writes its centre
figure first, indented, then one line per card in the given order:
`[number] label ✓ — tag (href)`, with the number in the card's tone (the label, when
there is no number). `✓` stands for `done: true`.

## 既知の制限

bento と hub の図は `container-type: inline-size` を持つため、内容に合わせた幅になる親の中では本来の幅が 0 になります。#221 で、図を直接の子に持つ親と、図を含む `table` に幅を与えて直しました。ただし、次の置き方では図の幅がまだ 0 になります（手元の Chromium で、320px と 1280px、bento と hub の両方で確認）。

- flex の子の中で、flex の子と図の間に包む要素が2段以上ある場合。たとえば `<div style="display:flex"><div><div>図</div></div></div>`。包む要素が1段（flex の子が図を直接持つ）なら幅は出ます。
- `display: inline-flex` の中で、図が包む要素の中にある場合。たとえば `<div style="display:inline-flex"><div>図</div></div>`。図が `inline-flex` の直接の子なら幅は出ます。
- `display: inline-grid` の中で、図が包む要素の中にある場合。図が `inline-grid` の直接の子なら幅は出ます。
- grid の列が内容幅で決まる場合のうち、`grid-template-columns: auto 1fr`、`max-content`、`fit-content(...)`。
  - 列が `auto` 1つだけの場合と、`auto auto` の場合は、幅が出ます。

このような場所に置くときは、親に幅を指定するか（たとえば `width: 100%` や `flex: 1`）、図を通常のブロックとして置いてください。
