# Icon arrays

`icon-array` is a typed figure kind (`ascii-artist-figure/1`) that repeats one
glyph `total` times in an auto-filling grid. The first `lit` glyphs are shown at
full strength and the rest are faint. To show growth without animation, put two
or more icon arrays in [still frames](still-frames.md) (for example 22 then 65).
The output is static HTML with one `<style>` inside the figure; no script,
animation or transition. Like every kind in `FIGURE_KINDS`, it works as an
`ascii-figure` envelope and as a `toon` fence named `icon-array`.

~~~toon
icon-array:
  title: 喜んでいる人
  icon: 🧑
  total: 65
  lit: 65
  label: 65体
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `icon` | One or two characters (an emoji works). |
| `total` | 1 to 200 glyphs. |
| `lit` | 0 to `total`; defaults to `total`. |
| `label` | Optional count line under the grid, such as `65体`. |
| `caption` | Optional line under the figure. |

The grid is one `role="img"` whose `aria-label` is the title, the label and
`lit/total`; each glyph is `aria-hidden`. An empty TOON cell means the field is
not set. Unknown fields raise `ValueError`. The Pages capture lane checks
[the 22-to-65 frames fixture](../tests/fixtures/growing-icon-frames.toon) at 320,
360, 600 and 1280 px for horizontal overflow.

## Text and ANSI

`figure_text(spec)` writes the title, then the glyphs ten to a row (lit ones are
the icon, unlit ones are `·`), then a count line: the label and `lit/total`
(`12体 — 12/23`), or `lit/total` alone. The count says how many are lit, so
nothing depends on colour, and `color=True` writes the same characters.
An emoji sequence in the icon (a ZWJ sequence, a flag, a VS16 emoji) stays one glyph; other
control and format characters are still written as `\uXXXX` escapes.
This ZWJ handling is not specific to icon arrays: every text kind writes its
authored text through the same `_term_literal`, so a ZWJ between two graphic
characters stays in a tree label, a checklist item or any other text too.
