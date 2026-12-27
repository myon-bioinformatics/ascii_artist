# Still frames

`frames` is a typed figure kind (`ascii-artist-figure/1`) that shows a change as
two to eight numbered still panels read in order. It replaces an animation with
static frames: the panels sit side by side and stack when the figure is narrower
than 40rem, joined by a static ▸ (▾ when stacked). There is no script, animation,
transition or GIF. Like every kind in `FIGURE_KINDS`, it works as an
`ascii-figure` envelope and as a `toon` fence named `frames`.

~~~toon
frames:
  title: 文脈圧縮の4コマ
  caption: 使用量が増え、圧縮で下がる。
  numbered: true
  frames[2]:
    - label: 開始
      diagram:
        layout: strip
        nodes[1]{id,label,tone,shape,value}:
          a,使用量,success,meter,45
        rows[1]:
          - [1]: a
    - label: 増加
      note: 長い会話で積み上がる
      diagram:
        layout: strip
        nodes[1]{id,label,tone,shape,value}:
          a,使用量,warning,meter,82
        rows[1]:
          - [1]: a
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `caption` | Optional line under the frames. |
| `numbered` | `true` (default; an empty TOON cell means the default) puts ①, ②, … before each label; `false` shows the label only. |
| `tabs` | `true` draws each caption as the row of all frame labels, its own one active; see [Labels as tabs](#labels-as-tabs). |
| `frames` | 2 to 8 entries of `{label, note?, duration_ms?, <body>}`. |

Each frame has exactly one body, keyed by its figure kind: `diagram` (any
layout; `layout: strip` is drawn inline without a second title), `grid`,
`checklist`, `sequence`, `icon-array`, `terminal`, `ui-mock` ([UI mocks](ui-mocks.md)) or `bento` ([bento grids](bento-grids.md)). The body is validated by that kind's own validator; its `title`
defaults to the frame label. A frame cannot hold a `panel`, a `card-board` or
another `frames`. Unknown fields raise `ValueError`.

The values in [the fixture](../tests/fixtures/context-compaction-frames.toon) are
illustrative, not measurements. The Pages capture lane checks the fixture at 320,
360, 600 and 1280 px for horizontal overflow.

## Authored frame timing

A timed sequence can attach `duration_ms` to every frame: a positive integer
in milliseconds, with the total within JavaScript's safe integer range.
Omit it from every frame for an untimed comparison. Mixed timed and untimed
frames are rejected rather than inventing missing timing. HTML captions and
text/ANSI keep the supplied durations in order, without rounding to GIF's
clock or actually animating. A GIF consumer (PSWB) can use the same validated
record, apply its encoding limits, and report timing changes independently.
The original 2–8 frame limit and static rendering remain unchanged.

## Labels as tabs

`tabs: true` (default `false`) draws each frame's caption as the row of all frame
labels, with that frame's own label bold, underlined and marked
`aria-current="true"`, the same look as [terminal tabs](terminal-windows.md#tabs). They
are plain text, not links or buttons. Use it for stills of one screen at several
widths or settings, such as Base / ≥480 px / ≥768 px.

~~~toon
frames:
  title: 幅ごとの見え方
  tabs: true
  frames[2]:
    - label: Base
      checklist:
        sections[1]:
          - heading: 1列
            items[1]{label,state}:
              カードを縦に積む,done
    - label: ≥768 px
      checklist:
        sections[1]:
          - heading: 3列
            items[1]{label,state}:
              hero が2列をまたぐ,done
~~~

~~~json
{
  "schema": "ascii-artist-figure/1",
  "kind": "frames",
  "data": {
    "title": "設定ごと",
    "tabs": true,
    "numbered": false,
    "frames": [
      {"label": "Light", "checklist": {"sections": [{"heading": "明るい", "items": [{"label": "白い背景", "state": "info"}]}]}},
      {"label": "Dark", "checklist": {"sections": [{"heading": "暗い", "items": [{"label": "黒い背景", "state": "info"}]}]}}
    ]
  }
}
~~~

## Step-by-step guide

Set `guide: true` on frames to select one panel at a time. Each panel pairs
its existing figure with its label, optional note and optional quoted reply.
Native radios work without scripts. At narrow widths the note moves below
the figure. Print and terminal output retain every step. Do not combine
guide with decorative tabs or nest the guide's form inside another form.

~~~toon
frames:
  title: 原稿の変換
  guide: true
  frames[3]:
    - label: 選択
      terminal:
        command: document.md
      note: 原稿を選択
      reply: 日本語も可
    - label: 実行
      terminal:
        command: convert
      note: 変換を開始
      reply: 元の原稿は保持
    - label: 完了
      terminal:
        command: saved
      note: 結果を確認
      reply: 保存済み
~~~

## Composing observations

[observation_frames](../scripts/observation_panels.py) accepts a title and two
to eight ordered triples of panel label, heading and text lines. The caller
selects samples, formats units and supplies the order. The helper packages
a checklist or terminal per panel, including optional display durations in
milliseconds. It returns a single `frames` record for TOON or
`make_figure("frames", **record["frames"])`. Use `observation_body` for a single
card. Neither helper imports the renderer or advances a simulation.
