"""sequence figure: a static ladder of actors and numbered messages."""
import re, unittest
from pathlib import Path

import ascii_artist as aa
from ascii_artist_cli_test_support import MOTION, assert_figure_round_trip

ROOT = Path(__file__).resolve().parents[1]
PAIR = [{"id": "c", "label": "端末", "tone": "info", "icon": ""}, {"id": "s", "label": "サーバ", "tone": "accent", "icon": ""}]


def fixture_spec():
    return aa.parse_figure((ROOT / "tests" / "fixtures" / "arp-four-party-sequence.toon").read_bytes(), input_format="toon")


def seq(**data):
    base = {"title": "TCP 3ウェイ", "actors": PAIR, "messages": [
        {"from": "c", "to": "s", "label": "SYN", "note": "接続要求", "reply": False, "lost": False},
        {"from": "s", "to": "c", "label": "SYN/ACK", "note": "応答", "reply": True, "lost": False},
        {"from": "c", "to": "s", "label": "ACK", "note": "", "reply": "", "lost": ""}]}
    base.update(data)
    return {"schema": aa.FIGURE_SCHEMA, "kind": "sequence", "data": base}


class SequenceTests(unittest.TestCase):
    def test_fixture_renders_ladder_phases_lost_and_reply(self):
        fragment = aa.figure_html(fixture_spec())
        self.assertTrue(fragment.startswith('<figure class="aa-seq"><style>'))
        self.assertIn("grid-template-columns:repeat(4,minmax(0,1fr))", fragment)
        self.assertIn("calc(7 * 100% / 8) 0/1px 100% no-repeat", fragment)
        self.assertEqual(fragment.count('<div class="aa-seq-actor"'), 4)
        self.assertIn('<span aria-hidden="true">💻</span> 端末</div>', fragment)
        self.assertEqual(re.findall(r'data-seq-message="(\d+)"', fragment), ["1", "2", "3", "4"])
        self.assertIn('<div class="aa-seq-phase">問い合わせ（1〜3）</div><div class="aa-seq-msg aa-seq-r" '
                      'data-seq-message="1" style="grid-column:1/span 2;--aa-span:2;', fragment)
        self.assertIn('<div class="aa-seq-msg aa-seq-r aa-seq-lost" data-seq-message="3" '
                      'style="grid-column:1/span 4;--aa-span:4;', fragment)
        self.assertIn('<span class="aa-seq-sr">端末 → PC C（届かない）：</span>', fragment)
        self.assertIn('<div class="aa-seq-phase">応答（4〜4）</div><div class="aa-seq-msg aa-seq-l aa-seq-reply" '
                      'data-seq-message="4" style="grid-column:1/span 3;--aa-span:3;--aa-c:#27865e">', fragment)
        self.assertIn("<small>全員へ</small><i></i></div>", fragment)
        self.assertTrue(fragment.endswith("</div><p>説明用の例で、実際の通信の記録ではない。</p></figure>"))
        self.assertEqual(fragment.count("<style>"), 1)
        self.assertIsNone(MOTION.search(fragment))

    def test_round_trip_template_and_idempotence(self):
        spec = fixture_spec()
        assert_figure_round_trip(spec)
        template = aa.figure_html(aa.figure_template("sequence"))
        self.assertIn('<div class="aa-seq-msg aa-seq-l aa-seq-reply" data-seq-message="2"', template)
        self.assertIsNone(MOTION.search(template))

    def test_protocol_examples_and_toon_blanks(self):
        tcp = aa.validate_figure(seq())["data"]
        self.assertEqual([(m["reply"], m["lost"], m["tone"]) for m in tcp["messages"]],
                         [(False, False, "info"), (True, False, "info"), (False, False, "info")])
        self.assertEqual(tcp["phases"], [])
        fragment = aa.figure_html(seq())
        self.assertIn('<div class="aa-seq-actor" style="--aa-c:var(--ui-accent,#9165c4);grid-column:2">サーバ</div>',
                      fragment)
        self.assertNotIn('<div class="aa-seq-phase">', fragment)
        self.assertTrue(fragment.endswith("<i></i></div></div></figure>"))
        dhcp = [{"id": "c", "label": "クライアント"}, {"id": "s", "label": "DHCPサーバ", "tone": ""}]
        steps = [("c", "s", "Discover"), ("s", "c", "Offer"), ("c", "s", "Request"), ("s", "c", "Ack")]
        examples = {
            "DHCP": seq(actors=dhcp, messages=[{"from": a, "to": b, "label": l} for a, b, l in steps]),
            "HTTPS": seq(messages=[{"from": "c", "to": "s", "label": "ClientHello"},
                                   {"from": "s", "to": "c", "label": "ServerHello・証明書", "reply": True},
                                   {"from": "c", "to": "s", "label": "鍵交換", "tone": "warning"},
                                   {"from": "c", "to": "s", "label": "暗号化したHTTP", "tone": "success"}],
                         phases=[{"label": "ハンドシェイク", "from": 1, "to": 3}]),
            "SMTP": seq(actors=PAIR + [{"id": "m", "label": "宛先のメールサーバ", "tone": "danger"}],
                        messages=[{"from": "c", "to": "s", "label": "MAIL FROM"},
                                  {"from": "s", "to": "m", "label": "転送"},
                                  {"from": "m", "to": "c", "label": "受信通知", "reply": True}]),
        }
        for name, spec in examples.items():
            with self.subTest(name=name):
                fragment = aa.figure_html(spec)
                count = len(spec["data"]["messages"])
                self.assertEqual(re.findall(r'data-seq-message="(\d+)"', fragment),
                                 [str(i) for i in range(1, count + 1)])
                self.assertIsNone(MOTION.search(fragment))

    def test_sequence_can_be_a_frame_body(self):
        tcp = seq()["data"]
        del tcp["title"]
        fragment = aa.figure_html({"schema": aa.FIGURE_SCHEMA, "kind": "frames", "data": {
            "title": "コマ", "frames": [{"label": "一", "sequence": tcp},
                                       {"label": "二", "sequence": dict(tcp, messages=tcp["messages"][:1])}]}})
        self.assertEqual(fragment.count('<figure class="aa-seq">'), 2)
        self.assertIn('<figcaption>① 一</figcaption><figure class="aa-seq"><style>', fragment)
        self.assertIsNone(MOTION.search(fragment))

    def test_text_is_escaped(self):
        bad = "<img src=x onerror=alert(1)>"
        fragment = aa.figure_html(seq(
            title=bad, caption=bad, phases=[{"label": bad, "from": 1, "to": 1}],
            actors=[dict(PAIR[0], label=bad, icon="<b>"), PAIR[1]],
            messages=[{"from": "c", "to": "s", "label": bad, "note": bad}]))
        self.assertNotIn("<img", fragment)
        self.assertNotIn("<b><", fragment)
        self.assertNotIn('"><b>"', fragment)
        self.assertIn("&lt;b&gt;", fragment)

    def test_invalid_sequences_are_rejected(self):
        message = {"from": "c", "to": "s", "label": "x"}
        cases = {
            "one actor": {"actors": PAIR[:1]},
            "six actors": {"actors": [{"id": str(i), "label": "a"} for i in range(6)]},
            "duplicate actor": {"actors": [PAIR[0], PAIR[0]]},
            "actor tone": {"actors": [dict(PAIR[0], tone="pink"), PAIR[1]]},
            "no messages": {"messages": []},
            "25 messages": {"messages": [message] * 25},
            "unknown actor": {"messages": [dict(message, to="z")]},
            "list endpoint": {"messages": [dict(message, to=["s"])]},
            "self message": {"messages": [dict(message, to="c")]},
            "reply type": {"messages": [dict(message, reply="yes")]},
            "message field": {"messages": [dict(message, delay=1)]},
            "phases type": {"phases": {}},
            "nine phases": {"phases": [{"label": "p", "from": 1, "to": 1}] * 9},
            "phase past end": {"phases": [{"label": "p", "from": 1, "to": 4}]},
            "phase zero": {"phases": [{"label": "p", "from": 0, "to": 1}]},
            "phase reversed": {"phases": [{"label": "p", "from": 2, "to": 1}]},
            "phase overlap": {"phases": [{"label": "p", "from": 1, "to": 2}, {"label": "q", "from": 2, "to": 3}]},
            "phase text": {"phases": [{"label": "p", "from": "1", "to": 1}]},
            "top field": {"transition": "fade"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    aa.validate_figure(seq(**data))


SGR = re.compile(r"\x1b\[[0-9;]*m")


def test_template():
    assert aa.figure_text(aa.figure_template("sequence")) == "\n".join([
        "Untitled sequence", "A · B", "1. A ──▶ B  Request", "2. B ╌╌▶ A  Reply"])


def test_phases_notes_lost_icons_caption_and_tones():
    spec = aa.make_figure("sequence", title="T", caption="cap", actors=[
        {"id": "c", "label": "Client", "icon": "💻", "tone": "accent"}, {"id": "s", "label": "Server"}],
        messages=[{"from": "c", "to": "s", "label": "hello", "note": "first", "tone": "warning"},
                  {"from": "c", "to": "s", "label": "again", "lost": True},
                  {"from": "s", "to": "c", "label": "ok", "reply": True}],
        phases=[{"label": "ask", "from": 1, "to": 2}, {"label": "answer", "from": 3, "to": 3}])
    assert aa.figure_text(spec) == "\n".join([
        "T", "💻 Client · Server", "── ask（1〜2）──", "1. Client ──▶ Server  hello", "   first",
        "2. Client ──✕ Server  again", "── answer（3〜3）──", "3. Server ╌╌▶ Client  ok", "cap"])
    out = aa.figure_text(spec, color=True)
    assert "\x1b[35m💻 Client\x1b[0m" in out and "\x1b[33mhello\x1b[0m" in out and "\x1b[36mok\x1b[0m" in out
    assert SGR.sub("", out) == aa.figure_text(spec)


def test_a_sequence_body_in_a_terminal_window():
    window = aa.make_figure("terminal", title="W", body={"sequence": aa.figure_template("sequence")["data"]})
    assert aa.figure_text(window).splitlines()[1:3] == [" Untitled sequence", " A · B"]


if __name__ == "__main__":
    unittest.main()
