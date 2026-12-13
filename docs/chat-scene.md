# Chat scenes

`chat-scene` is a typed figure kind (`ascii-artist-figure/1`) for a still
conversation: a row of cast members and speech bubbles on the left or right. A
named stage marks who is speaking by dimming, darkening or graying the others.
Everything is static HTML with one `<style>` inside the figure: no script,
animation or transition, and no dependency on a page's own chat classes. Like
every kind in `FIGURE_KINDS`, it works as an `ascii-figure` envelope and as a
`toon` fence named `chat-scene`.

~~~toon
chat-scene:
  title: dim_others の例（話しているのはミナ）
  stage: dim_others
  speaker: mina
  cast[3]{id,name,icon}:
    mina,ミナ,🧑‍🚀
    taro,タロウ,🧑‍🔬
    hana,ハナ,🧑‍🍳
  messages[2]{who,side,text}:
    mina,left,次の確認は、ファイルがあるかどうかだけで進めます。
    you,right,了解。足りないときだけ呼んでください。
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `caption` | Optional line under the bubbles. |
| `stage` | `none` (default), `dim_others` (`opacity:.5`), `darken_others` (`filter:brightness(.5)`) or `gray_others` (`filter:grayscale(1)`). It applies to the cast row only. |
| `speaker` | A cast `id`; required exactly when `stage` is not `none`. The speaker's cast entry gets `aria-current="true"`. |
| `cast` | 1 to 8 entries of `{id, name, icon?}`; `id` is unique and cannot be `you`; `icon` is at most 16 characters. |
| `messages` | 1 to 32 entries of `{who, text, side?}`. `who` is a cast `id` or `you`. `side` is `left` or `right`; it defaults to `right` for `you` and `left` for the cast (the `bubble_left` / `bubble_right` names). |

A bubble from the cast shows the icon and name above the text; a bubble from
`you` shows the text only. An empty TOON cell means the default. Unknown fields
raise `ValueError`. The Pages capture lane checks
[the fixture](../tests/fixtures/chat-scene-dim-others.json) with every stage at
320, 360, 600 and 1280 px for horizontal overflow.
