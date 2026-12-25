"""figure_render(spec, "ansi") without color is what main wrote: 16-colour SGR whatever the environment.

Only an explicit color="auto" reads NO_COLOR, FORCE_COLOR, TERM and the TTY. The pins in figure-text-sha256.json are
main's figure_text(color=True) bytes, so the default must reproduce them."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

PINS = json.loads((ROOT / "tests" / "fixtures" / "figure-text-sha256.json").read_text(encoding="utf-8"))


class Stream:
    def __init__(self, tty):
        self.tty = tty

    def isatty(self):
        return self.tty


TONED = aa.make_figure("tree", title="Plan", nodes=[{"label": "root", "tag": "hot", "tone": "danger"}])


def specs():
    found = {"template:" + kind: aa.figure_template(kind) for kind in aa.FIGURE_KINDS}
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            found["fixture:" + path.name] = aa.parse_figure(path.read_bytes(), input_format="toon")
        except ValueError:
            continue
    return found


def digest(call):
    try:
        out = call()
    except ValueError:
        return "ValueError"
    return hashlib.sha256(out.encode("utf-8")).hexdigest()


@pytest.fixture
def hostile_env(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "1")
    monkeypatch.setenv("TERM", "dumb")
    monkeypatch.delenv("FORCE_COLOR", raising=False)
    monkeypatch.delenv("COLORTERM", raising=False)


def test_default_ansi_equals_main_in_a_piped_environment_with_no_color(hostile_env, monkeypatch):
    monkeypatch.setattr(sys, "stdout", Stream(False))
    for name, spec in specs().items():
        assert digest(lambda: aa.figure_render(spec, "ansi")) == PINS[name]["ansi"], name
        assert digest(lambda: aa.figure_ansi(spec)) == PINS[name]["ansi"], name
    assert aa.figure_render(TONED, "ansi") == aa.figure_text(TONED, color=True)
    assert "\x1b[31m" in aa.figure_render(TONED, "ansi")


def test_default_ansi_ignores_a_tty_and_colorterm_too(monkeypatch):
    monkeypatch.setenv("COLORTERM", "truecolor")
    monkeypatch.setenv("TERM", "xterm-256color")
    monkeypatch.setattr(sys, "stdout", Stream(True))
    assert aa.figure_render(TONED, "ansi") == aa.figure_text(TONED, color=True)
    assert aa.figure_render(TONED, "ansi", env={"NO_COLOR": "1"}, stream=Stream(False)) == aa.figure_text(TONED, color=True)


def test_default_ansi_equals_main_in_a_real_piped_process():
    code = ("import hashlib, ascii_artist as aa;"
            "spec = aa.make_figure('tree', title='Plan', nodes=[{'label': 'root', 'tag': 'hot', 'tone': 'danger'}]);"
            "print(hashlib.sha256(aa.figure_render(spec, 'ansi').encode()).hexdigest())")
    env = {"NO_COLOR": "1", "TERM": "dumb", "PATH": ""}
    out = subprocess.run([sys.executable, "-S", "-c", code], cwd=ROOT, env=env, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert out.stdout.strip() == hashlib.sha256(aa.figure_text(TONED, color=True).encode()).hexdigest()


def test_explicit_auto_is_what_reads_the_environment(hostile_env, monkeypatch):
    spec = TONED
    assert aa.figure_render(spec, "ansi", color="auto", env={}, stream=Stream(False)) == aa.figure_text(spec)
    assert aa.figure_render(spec, "ansi", color="auto", env={"FORCE_COLOR": "1"}, stream=Stream(False)) == \
        aa.figure_text(spec, color=True)
    assert aa.figure_render(spec, "ansi", color="auto", env={"NO_COLOR": "1"}, stream=Stream(True)) != \
        aa.figure_text(spec, color=True)


@pytest.mark.parametrize("kind", ("set-relation", "diagram"))
@pytest.mark.parametrize("tty", (False, True))
@pytest.mark.parametrize("color", (None, "auto", "always"))
def test_kinds_without_an_ansi_renderer_raise_main_error_in_every_environment(kind, tty, color, monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, kind, raising=False)   # a kind without a terminal renderer
    spec = aa.figure_template(kind)
    options = {} if color is None else {"color": color}
    for env in ({}, {"NO_COLOR": "1"}, {"TERM": "dumb"}, {"FORCE_COLOR": "1"}):
        with pytest.raises(ValueError) as caught:
            aa.figure_render(spec, "ansi", env=env, stream=Stream(tty), **options)
        with pytest.raises(ValueError) as main:
            aa.figure_text(spec, color=True)
        assert str(caught.value) == str(main.value)
        assert "figure text requires" in str(caught.value)


@pytest.mark.parametrize("tty", (False, True))
def test_never_gives_the_plain_text_of_every_text_kind_including_grid(tty):
    for kind in ("grid", "tree", "checklist"):
        spec = aa.figure_template(kind)
        assert aa.figure_render(spec, "ansi", color="never", env={}, stream=Stream(tty)) == aa.figure_text(spec)


def test_color_depth_alone_still_means_colour():
    assert "\x1b[38;5;" in aa.figure_render(TONED, "ansi", color_depth="256")
    assert aa.figure_render(TONED, "ansi", color_depth="16") == aa.figure_text(TONED, color=True)
