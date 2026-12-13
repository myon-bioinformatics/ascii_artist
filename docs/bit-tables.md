# Bit tables

`bits` is a typed figure kind (`ascii-artist-figure/1`) for octet and bit tables:
rows of equal-width cells, each with an optional label, and optional span bars
under the rows that name column ranges (for example the network and host parts
of an address). Numbers use tabular figures and the cell text shrinks with the
figure width. The output is static HTML with one `<style>` inside the figure; no
script, animation or transition. Like every kind in `FIGURE_KINDS`, it works as an
`ascii-figure` envelope and as a `toon` fence named `bits`.

~~~toon
bits:
  title: サブネットマスク（例）
  columns: 4
  rows[2]:
    - label: IPアドレス
      cells[4]{text,tone}:
        "192",info
        "168",info
        "10",info
        "25",warning
    - label: マスク
      cells[4]{text,tone}:
        "255",info
        "255",info
        "255",info
        "0",warning
  spans[2]{from,to,label,tone}:
    1,3,ネットワーク部 (/24),info
    4,4,ホスト部,warning
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `caption` | Optional line under the table. |
| `columns` | 1 to 16; defaults to the number of cells in the first row. |
| `rows` | 1 to 16 entries of `{label?, cells}`. Every row has exactly `columns` cells of `{text, tone?}`; `text` is at most 16 characters and `tone` is `neutral` (default), `accent`, `info`, `success`, `warning` or `danger`. |
| `spans` | Optional, up to 16 entries of `{from, to, label, tone?}`: 1-based column ranges that do not overlap. |

Rows do not wrap on their own: write 32 bits as four rows with `columns: 8`. A
cell `text` must be a string, so quote values that TOON would read
as numbers (such as `"192"`). An empty TOON cell means the field is not set. Unknown fields raise `ValueError`.
The Pages capture lane checks [the fixture](../tests/fixtures/subnet-mask-bits.json)
at 320, 360, 600 and 1280 px for horizontal overflow and equal cell widths.
