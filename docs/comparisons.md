# Comparisons

`compare` is a typed figure kind (`ascii-artist-figure/1`) for a two-sided
comparison such as TCP vs UDP. Each side has a label, an optional body and an
optional verdict pill. The sides sit side by side when there is room for two
11rem tracks and stack otherwise. The output is static HTML; no script,
animation or transition. Like every kind in `FIGURE_KINDS`, it works as an
`ascii-figure` envelope and as a `toon` fence named `compare`.

~~~toon
compare:
  title: AIに描かせる vs 素材から選ばせる
  sides[2]:
    - label: AIに描かせた時
      tone: danger
      verdict: × 絵柄がそろわない
      body:
        text: 1枚ごとに顔・線の太さ・色がばらばらになる。
    - label: 素材サイトから選ばせた時
      tone: success
      verdict: ✓ 絵柄がそろう
      body:
        icon-array:
          icon: 🧑
          total: 3
          lit: 3
          label: 3枚
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `caption` | Optional line under the sides. |
| `sides` | Exactly 2 entries of `{label, tone?, verdict?, body?}`. `tone` is `neutral` (default), `accent`, `info`, `success`, `warning` or `danger`. |

A `body` has exactly one key: `text` (up to 400 characters) or one figure kind
out of `diagram`, `grid`, `checklist`, `sequence`, `icon-array` and `bits`. A figure
body is validated by its own kind and its `title` defaults to the side label; a
body titled like its side keeps that title for screen readers only, so it is not
shown twice. `layout: strip` diagrams are drawn inline. A side cannot hold a
`panel`, `card-board`, `frames` or another `compare`. An empty TOON cell means
the field is not set. Unknown fields raise `ValueError`. The Pages capture lane
checks [the fixture](../tests/fixtures/drawn-vs-picked-compare.json) at 320, 360,
600 and 1280 px for horizontal overflow and the stacking.
