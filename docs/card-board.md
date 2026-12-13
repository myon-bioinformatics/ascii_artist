# Card boards

`card-board` is a typed figure kind (`ascii-artist-figure/1`) for a sheet of small
cards: a title, a badge, one to three caption lines and an optional
[strip diagram](strip-diagrams.md), plus an optional quick-reference table. The
grid and the table are two projections of the same cards, so each fact is written
once. Like every kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope and
as a `toon` fence named `card-board`. The output is static HTML with one `<style>`
inside the figure; no script, animation or transition.

~~~toon
card-board:
  title: AIエージェント設計パターン 12
  legend[2]{key,label,tone,mark}:
    agent,エージェント,accent,🤖
    stop,停止・却下,danger,■
  table:
    title: 早見表
    columns[2]{key,label,scale}:
      cost,コスト,ordinal
      watch,気をつける点,text
    scale[3]: 低,中,高
  cards[1]:
    - id: single
      title: 単一実行
      badge: Single
      lines[2]{text,tone}:
        1体が最初から最後まで担当,plain
        小さい修正は**これが最速**,warn
      facts:
        cost: 低
        watch: 見落としが1体ぶんしか防げない
      diagram:
        layout: strip
        nodes[2]{id,label,tone,icon}:
          a,担当,success,🤖
          d,完了,neutral,✓
        rows[2]:
          - [1]: a
          - [1]: d
        edges[1]{source,target}:
          a,d
~~~

## Fields

- `title` (required), `caption`, `footer` (one note line under the board),
  `tags` (0–8 short chips beside the title), `numbered` (bool; prefixes card titles
  with `1.`, `2.`, …).
- `legend`: 0–8 entries `{key,label,tone,mark}`; `tone` is one of the six diagram
  tones, `mark` is one or two characters (emoji allowed). Keys are unique.
- `layout`: `grid` (default) or `rows`. `columns` (1–4, default 4) is the most
  grid columns and is rejected for `rows`. Grid tracks are at least 15rem, so the
  actual count follows the container (one column at 320 px). `rows` puts the card
  text on the left and the diagram on the right, stacking below about 41rem.
- `cards`: 1–16. Each card has a unique `id`, `title`, `lines` (1–3 of
  `{text,tone}` with `tone` `plain`, `warn` or `tip`), and optionally `badge`,
  `badge_tone` (default `info`), `href` (absolute HTTPS only; the title becomes a
  link), `diagram` (`layout: strip` only; its title defaults to the card title),
  `ui-mock` (a [UI mock](ui-mocks.md) instead of the strip, not both; its title
  also defaults to the card title) and `facts`.
- In a line, only a paired, nonempty `**word**` becomes `<strong>`; every other
  character, including HTML, is escaped text.
- `table`: `columns` (1–6 of `{key,label,scale}`, `scale` `text` or `ordinal`),
  optional `title` and `row_label` (default `パターン`). `scale` (2 or 3 levels)
  is required exactly when a column is ordinal; levels are shown as
  success / warning / danger pills in that order (two levels: success / danger).
  With a table, every card's `facts` has exactly the column keys, and an ordinal
  value must be one of the levels.
- An empty string (an empty TOON table cell) for `layout`, `badge_tone`, a line
  `tone` or a column `scale` means the default.

Below a container width of 40rem the table turns into one block per row with
the column name before each value. The ordinal pills are presentation of the
author's values; the board does not compute or source them.

[`tests/fixtures/agent-pattern-board.json`](../tests/fixtures/agent-pattern-board.json)
is the regression input. The existing Chromium lane checks it in both layouts and
themes at 320, 360, 600 and 1280 px without adding screenshots.

## Terminal projection

Use the **same typed figure** for HTML and terminal output. The host uses
its existing Markdown/TOON decoder and passes
`{"schema":"ascii-artist-figure/1","kind":"card-board","data":...}` to
`figure_html(spec)` or `figure_text(spec, color=False)`. From a JSON envelope:

```sh
python -S ascii_artist.py figure board.json --to text
python -S ascii_artist.py figure board.json --to ansi
```

Text is the default for this terminal API; ANSI is explicit and adds only
fixed SGR colors for badges and the legend. Redirect text to logs or pipes.
The labels, links and labeled facts remain readable without colors. Nested
diagrams and UI mocks are not yet supported in this terminal projection and are
rejected rather than silently dropped. Keep the original Markdown/TOON for editing:
HTML and terminal output are projections, not lossless reverse parsers.
