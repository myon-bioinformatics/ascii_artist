# Sequence ladders

`sequence` is a typed figure kind (`ascii-artist-figure/1`) for a ladder diagram:
two to five actors as columns and up to 24 numbered messages as rows, read top to
bottom. Lifelines are a static background, a reply is a dashed line and a lost
message ends in ✕. The output is static HTML with one `<style>` inside the
figure; no script, animation or transition. Like every kind in `FIGURE_KINDS`, it
works as an `ascii-figure` envelope and as a `toon` fence named `sequence`.

~~~toon
sequence:
  title: TCP 3ウェイ
  actors[2]{id,label,tone,icon}:
    c,端末,info,
    s,サーバ,accent,
  messages[3]{from,to,label,note,reply,lost}:
    c,s,SYN,接続要求,false,false
    s,c,SYN/ACK,応答,true,false
    c,s,ACK,了解！,false,false
~~~

## Fields

| Field | Meaning |
| --- | --- |
| `title` | Required figure title. |
| `caption` | Optional line under the ladder. |
| `actors` | 2 to 5 entries of `{id, label, tone?, icon?}`. `tone` is `neutral` (default), `accent`, `info`, `success`, `warning` or `danger`; `icon` is at most 16 characters. |
| `messages` | 1 to 24 entries of `{from, to, label, note?, reply?, lost?, tone?}`. `from` and `to` are different actor ids; send to several actors with one row each. `reply` draws a dashed line, `lost` ends the line in ✕, `tone` defaults to `info`. Numbers 1, 2, … are added in order. |
| `phases` | Optional, up to 8 entries of `{label, from, to}`: ordered, nonoverlapping 1-based message ranges. Each phase is a band above its first message. |

An empty TOON cell means the field is not set. Each message also carries a
visually hidden "from → to：" text, so a screen reader hears the direction.
Unknown fields raise `ValueError`. The Pages capture lane checks
[the four-party ARP fixture](../tests/fixtures/arp-four-party-sequence.json),
whose labels are long, at 320, 360, 600 and 1280 px for horizontal overflow.
