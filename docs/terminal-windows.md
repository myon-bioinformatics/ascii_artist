# Terminal windows

`terminal` is a typed figure kind (`ascii-artist-figure/1`) that draws a terminal
window: a title bar with three decorative dots, an optional `$` command, one
figure as the output, a log, a status line and a legend. The window always uses
**fixed dark colours** (text `#d6dbe6` on `#0f1420`, 13:1), whatever the page
theme. Inside it the shared tones are swapped for lighter twins so that a nested
tree, sequence, strip or checklist keeps its contrast. Times are data: nothing
ticks, types or blinks, and there is no script, animation or transition. Like
every kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope and as a
`toon` fence named `terminal`. It is also a [still frames](still-frames.md) body.

~~~toon
terminal:
  title: ~/app · zsh
  command: claude --model sonnet --advisor opus
  body:
    diagram:
      layout: strip
      nodes[3]{id,label,tone,shape,value,threshold,display}:
        f,which file,warning,meter,64,75,0.64 split
        t,which tool,success,meter,81,75,0.81 sharp
        r,retry or stop,success,meter,98,75,0.98 sharp
      rows[1]:
        - [3]: f,t,r
  log[3]{time,actor,text,tone}:
    "23:49:02",search,mapped 4 modules,info
    "23:49:04",jev,retry or stop → stop + ask,success
    "23:49:06",opus,same error x2 · advice sent,accent
  status[3]{key,value,tone}:
    subagents,[3/3],info
    opus,[on call],accent
    jev,[1647 forks],success
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required; shown in the title bar. |
| `command` | Optional one-line command after a `$` prompt. |
| `body` | Optional object with exactly one of `diagram` (strip layout only, so meters with `threshold` and `display` work), `tree`, `sequence` or `checklist`. It takes the window title, kept for screen readers only. |
| `frames` | Optional 1 to 64 screens of `label` (up to 40 characters, distinct) and `lines` (up to 200 lines of up to 400 characters). A line is text, or `text` with an optional `tone` and `strong: true` to colour and emphasise it. Not with `body`. |
| `log` | 0 to 40 lines of `time` (a string of up to 16 characters), `actor` (up to 24), `text` and optional `tone`. |
| `status` | 0 to 8 `key`/`value` pairs with an optional `tone`. |
| `legend` | 0 to 8 entries of `key`, `label`, `tone` and `mark` (1 or 2 characters), as in a card board. |
| `caption` | Optional muted line at the bottom of the window. |
| `tabs` | Optional 1 to 6 tab names beside the title, exactly one active; see [Tabs](#tabs). |

Tones are `neutral` (default), `accent`, `info`, `success`, `warning` and `danger`;
each one is at least 4.5:1 on the dark background. The log is a three-column grid
(time, actor, text). In a narrow window the text goes under the actor. An empty
cells that contain `:` (such as times) need double quotes in
TOON. An empty TOON cell means the field is not set. Unknown fields raise `ValueError`. The Pages
capture lane checks [the advisor session fixture](../tests/fixtures/advisor-session-terminal.json)
and a window with a tree body and long text at 320, 360, 600 and 1280 px, in both
themes, for horizontal overflow and for the fixed colours.

## Stepping through screens

`frames` turns the window into a hand-stepped terminal: each screen's label wraps a
native radio, and the screen is a `<pre>` shown by `:has(>input:checked)`. There is
still no script, animation or transition; the first screen is shown and the reader
moves with a click or the arrow keys. Each `<pre>` takes its label as `aria-label`.
Each window is its own `<form>`, so two windows never share a radio group, even two
identical ones, and no `id` is written. A host that puts windows inside its own
`<form>` loses that scope (browsers drop a nested form); the radio name, taken from
the figure's data, then keeps different windows apart.

~~~toon
terminal:
  title: 受付の列
  command: queue watch
  frames[2]:
    - label: 9:00
      lines[2]: 🟦🟦⬜ 2人,窓口 1
    - label: 9:10
      lines[2]:
        - 🟦⬜⬜ 1人
        - text: ⚠️ 窓口 1 が休憩
          tone: warning
          strong: true
~~~

A coloured line takes the window's dark tones (`neutral`, `accent`, `info`, `success`,
`warning`, `danger`); `strong` draws it in bold. `figure_text` keeps the words, and with
`color=True` (`figure --to ansi`) the same tone and bold come out as ANSI.

`figure_text(spec)` writes the same window as plain Unicode text for a terminal:
the title bar, the `$` command, each screen under a `── label ──` line, then the
log, status, legend and caption.

`tabs` are written as their own row right under the title line: each tab in
brackets, and the active one wrapped in asterisks inside its brackets, such as
`[Mobile] [Tablet] [*Laptop*] [Desktop]`. The `[*…*]` marker does not rely on
colour; with `color=True` the active label is also bold, and the marker stays.
Labels go through the same escaping as every other text, so they cannot write
escape sequences. Before that, each label escapes `\`, `[`, `]` and `*` with a
backslash, so a label such as `*Laptop*` or `a] [b` cannot look like the `[*…*]`
marker or like two tabs, and a backslash written in a label (`\\u202e`) differs
from the `\u202e` that stands for a control character. For example, a non-active
`*Laptop*` is written `[\*Laptop\*]`, the single label `a] [b` is `[a\] \[b]`, and
an active `a*b` is `[*a\*b*]`. Labels without these four characters, and windows
without `tabs`, keep their earlier text.

## Tabs

`tabs` (optional, 1 to 6 entries of `{label, active}`) writes a row of tab names after
the title in the title bar, such as Mobile / Tablet / Laptop / Desktop. They are
**neither links nor buttons**, just text in a row: exactly one tab has
`active: true`, and it is bold, underlined and marked `aria-current="true"` (an empty
TOON cell means `false`). Labels are up to 40 characters; the row wraps in a
narrow window. The inactive tabs keep the title-bar text colour and the active one
is `#d6dbe6`; both are at least 4.5:1 on the bar, measured in the tests. The tab CSS
is written only when a window has tabs.

~~~toon
terminal:
  title: bento.css
  tabs[4]{label,active}:
    Base,
    ≥480,
    ≥768,true
    ≥1024,
  command: cat bento.css
~~~

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "terminal",
  "data": {
    "title": "端末の幅",
    "tabs": [
      {"label": "Mobile", "active": false},
      {"label": "Tablet", "active": false},
      {"label": "Laptop", "active": true},
      {"label": "Desktop", "active": false}
    ],
    "log": [{"time": "10:00:00", "actor": "view", "text": "940px · 3 cols", "tone": "info"}]
  }
}
~~~
