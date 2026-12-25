# Prompt blocks

`prompt` is a typed figure kind (`ascii-artist-figure/1`) for instructions meant to
be pasted into an agent: a title, an optional target, one to twelve numbered steps
and an optional guard line. The steps are shown as literal text in one block with
`user-select: all`, so a single tap or click selects the whole block. There is no
copy button and no script, animation or transition. The block is an example: the
figure never runs or checks the instructions, so say on the page what they do. Like
every kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope and as a
`toon` fence named `prompt`.

~~~toon
prompt:
  title: Claude Code に貼る指示
  target: Claude Code
  steps[4]:
    - メインを Sonnet、助言役を Opus にする。
    - 読み取り専用の Haiku サブエージェントを3つ作る。
    - CLAUDE.md に「方針確定前・同じエラー2回・完了前に相談」を1行足す。
    - 変更はまず差分で見せ、承認まで編集しない。
  guard: 実行前にかならず差分を見せる
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `target` | Optional tool or agent the prompt is for, shown as （対象: …） after the title. |
| `steps` | 1 to 12 steps, each up to 400 characters on one line. |
| `guard` | Optional line under the steps (up to 400 characters), such as "show the diff first". It is part of the selectable block. |
| `caption` | Optional line under the figure, outside the selectable block. |

Text is HTML-escaped and shown as written. An empty TOON cell means the field is
not set. Unknown fields raise `ValueError`. The Pages capture lane checks
[the advisor prompt fixture](../tests/fixtures/advisor-setup-prompt.toon) and a
prompt with very long steps at 320, 360, 600 and 1280 px for horizontal overflow.
