"""figure CLI: --format (with --to as its alias), --input-format, terminal colour options and Windows VT."""
from __future__ import annotations

import io, json, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ascii_artist as aa  # noqa: E402

SPEC = aa.make_figure("tree", title="Plan", nodes=[
    {"label": "root", "tag": "ok", "tone": "success",
     "children": [{"label": "leaf", "tag": "risk", "tone": "danger"}]}])
TOON = "tree:\n  title: Plan\n  nodes[1]:\n    - label: root\n      tag: ok\n      tone: success\n" \
       "      children[1]{label,tag,tone}:\n        leaf,risk,danger\n"
TARGETS = ("html", "ansi", "text", "json", "toon", "markdown")


@pytest.fixture
def source(tmp_path):
    path = tmp_path / "figure.json"
    path.write_text(json.dumps(SPEC), encoding="utf-8")
    return str(path)


@pytest.fixture
def run(monkeypatch, capsys):
    for name in ("NO_COLOR", "FORCE_COLOR", "COLORTERM"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("TERM", "xterm")

    def call(argv):
        try:
            rc = aa.main(argv)
        except SystemExit as exc:
            rc = exc.code
        out, err = capsys.readouterr()
        return rc, out, err
    return call


def test_spec_tree_is_valid_and_coloured():
    assert aa.validate_figure(SPEC) == SPEC
    assert "\x1b[31m" in aa.figure_text(SPEC, color=True)


@pytest.mark.parametrize("target", TARGETS)
def test_format_and_to_alias_give_the_same_bytes(run, source, target):
    assert run(["figure", source, "--format", target]) == run(["figure", source, "--to", target])


def test_default_outputs_keep_their_earlier_bytes(run, source):
    assert run(["figure", source]) == (0, aa.figure_html(SPEC) + "\n", "")
    assert run(["figure", source, "--format", "text"]) == (0, aa.figure_text(SPEC) + "\n", "")
    # Without --color, ansi stays SGR-always in 16 colours even when piped, as before.
    assert run(["figure", source, "--format", "ansi"]) == (0, aa.figure_text(SPEC, color=True) + "\n", "")


def test_format_and_to_together_is_a_usage_error(run, source):
    rc, out, err = run(["figure", source, "--format", "text", "--to", "ansi"])
    assert (rc, out) == (2, "") and "not allowed with" in err


def test_toon_input_matches_json_input(run, source, tmp_path):
    path = tmp_path / "figure.toon"
    path.write_text(TOON, encoding="utf-8")
    for target in TARGETS:
        if target != "markdown":
            assert run(["figure", str(path), "--input-format", "toon", "--format", target]) == \
                run(["figure", source, "--format", target])
    # 📜 markdown keeps the input's language: TOON in → TOON fence body, JSON in → the JSON fence as before.
    assert run(["figure", str(path), "--input-format", "toon", "--format", "markdown"]) == \
        (0, aa.figure_markdown(SPEC, body="toon"), "")
    assert run(["figure", source, "--format", "markdown"]) == (0, aa.figure_markdown(SPEC), "")
    rc, out, _ = run(["figure", str(path), "--input-format", "toon", "--format", "markdown"])
    assert out.startswith("\x60\x60\x60ascii-figure\ntree:\n") and aa._fence_figure(out.split("\n", 1)[1].rsplit("\x60\x60\x60", 1)[0]) == SPEC
    rc, out, err = run(["figure", source, "--input-format", "toon"])
    assert (rc, out) == (2, "")


def test_missing_toon_codec_is_a_usage_error(run, monkeypatch, tmp_path):
    monkeypatch.setattr(aa, "_TOON_PROVIDERS", ())
    monkeypatch.setattr(aa, "_TOON_INSTALLED_NAME", "_ascii_artist_toon_absent_for_test")
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)
    path = tmp_path / "figure.toon"
    path.write_text(TOON, encoding="utf-8")
    rc, out, err = run(["figure", str(path), "--input-format", "toon"])
    assert (rc, out) == (2, "") and "TOON input needs" in err


def test_color_auto_follows_the_environment(run, source, monkeypatch):
    plain = run(["figure", source, "--format", "ansi", "--color", "auto"])
    assert plain == (0, aa.figure_text(SPEC) + "\n", "")  # captured stdout is not a TTY
    monkeypatch.setenv("FORCE_COLOR", "1")
    monkeypatch.setenv("TERM", "xterm-256color")
    rc, out, _ = run(["figure", source, "--format", "ansi", "--color", "auto"])
    assert rc == 0 and "\x1b[38;5;" in out
    monkeypatch.setenv("NO_COLOR", "1")
    assert run(["figure", source, "--format", "ansi", "--color", "auto"]) == plain
    assert run(["figure", source, "--format", "ansi", "--color", "never"]) == plain


def test_color_depth_and_theme(run, source):
    rc, dark, _ = run(["figure", source, "--format", "ansi", "--color", "always", "--color-depth", "truecolor"])
    assert rc == 0 and "\x1b[38;2;" in dark
    rc, light, _ = run(["figure", source, "--format", "ansi", "--color-depth", "truecolor", "--theme", "light",
                        "--color", "always"])
    assert rc == 0 and "\x1b[38;2;" in light and light != dark
    # --color-depth alone keeps the always default and only changes the depth.
    rc, deep, _ = run(["figure", source, "--format", "ansi", "--color-depth", "256"])
    assert rc == 0 and "\x1b[38;5;" in deep


@pytest.mark.parametrize("target", ("html", "text", "json", "toon", "markdown"))
@pytest.mark.parametrize("option", (["--color", "always"], ["--color-depth", "16"], ["--theme", "light"]))
def test_terminal_options_need_ansi(run, source, target, option):
    rc, out, err = run(["figure", source, "--format", target, *option])
    assert (rc, out) == (2, "") and "apply to --format ansi only" in err


@pytest.mark.parametrize("env", ({}, {"NO_COLOR": "1"}, {"TERM": "dumb"}, {"FORCE_COLOR": "1"}))
@pytest.mark.parametrize("option", ([], ["--color", "auto"], ["--color", "always"], ["--color-depth", "256"]))
def test_ansi_kind_error_is_the_cli_message_in_every_environment(run, tmp_path, monkeypatch, env, option):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    path = tmp_path / "diagram.json"
    path.write_text(json.dumps(aa.figure_template("diagram")), encoding="utf-8")
    rc, out, err = run(["figure", str(path), "--format", "ansi", *option])
    assert (rc, out) == (2, "")
    assert err == "ascii_artist.py: error: figure kind 'diagram' has no ansi renderer\n"
    # never is the plain text, which the same figure has no twin for either
    rc, out, err = run(["figure", str(path), "--format", "ansi", "--color", "never"])
    assert rc == 2 and "figure text requires" in err


def test_unsupported_ansi_kind_and_unreadable_input_keep_exit_codes(run, tmp_path, monkeypatch):
    monkeypatch.delitem(aa._FIGURE_ANSI, "diagram")   # stands in for a kind without a terminal renderer
    path = tmp_path / "grid.json"
    path.write_text(json.dumps(aa.figure_template("grid")), encoding="utf-8")
    assert run(["figure", str(path), "--format", "text"])[0] == 0
    assert run(["figure", str(path), "--format", "ansi"])[0] == 0
    path = tmp_path / "diagram.json"
    path.write_text(json.dumps(aa.figure_template("diagram")), encoding="utf-8")
    rc, out, err = run(["figure", str(path), "--format", "ansi"])
    assert (rc, out) == (2, "") and "figure kind 'diagram' has no ansi renderer" in err
    assert run(["figure", str(tmp_path / "missing.json")])[0] == 1


class _Stream(io.StringIO):
    def __init__(self, tty):
        super().__init__()
        self.tty = tty

    def isatty(self):
        return self.tty


def test_enable_windows_vt_only_for_sgr_on_a_windows_console():
    calls = []
    system = calls.append
    assert aa._enable_windows_vt("\x1b[31mx", _Stream(True), name="posix", system=system) is False
    assert aa._enable_windows_vt("plain", _Stream(True), name="nt", system=system) is False
    assert aa._enable_windows_vt("\x1b[31mx", _Stream(False), name="nt", system=system) is False
    assert aa._enable_windows_vt("\x1b[31mx", object(), name="nt", system=system) is False
    assert calls == []
    assert aa._enable_windows_vt("\x1b[31mx", _Stream(True), name="nt", system=system) is True
    assert calls == [""]


def test_enable_windows_vt_defaults_use_os(monkeypatch):
    calls = []
    monkeypatch.setattr(aa.os, "name", "nt")
    monkeypatch.setattr(aa.os, "system", calls.append)
    assert aa._enable_windows_vt("\x1b[0m", _Stream(True)) is True
    assert calls == [""]


@pytest.fixture
def toned(tmp_path):
    spec = aa.make_figure("tree", title="Plan", nodes=[{"label": "root", "tag": "hot", "tone": "danger"}])
    path = tmp_path / "toned.json"
    path.write_text(json.dumps(spec), encoding="utf-8")
    return str(path), spec


@pytest.mark.parametrize("option", ([], ["--color", "always"]))
def test_cli_always_is_16_colours_under_truecolor_and_256color(run, toned, monkeypatch, option):
    path, spec = toned
    monkeypatch.setenv("COLORTERM", "truecolor")
    monkeypatch.setenv("TERM", "xterm-256color")
    rc, out, _ = run(["figure", path, "--format", "ansi", *option])
    assert (rc, out) == (0, aa.figure_text(spec, color=True) + "\n", )[:2]
    assert "\x1b[31m" in out and "\x1b[38;" not in out


@pytest.mark.parametrize("option, marker", ((["--color", "always", "--color-depth", "truecolor"], "\x1b[38;2;"),
                                            (["--color", "always", "--color-depth", "256"], "\x1b[38;5;"),
                                            (["--color-depth", "256"], "\x1b[38;5;")))
def test_cli_explicit_depth_is_respected_with_always(run, toned, monkeypatch, option, marker):
    path, _ = toned
    monkeypatch.setenv("COLORTERM", "truecolor")
    rc, out, _ = run(["figure", path, "--format", "ansi", *option])
    assert rc == 0 and marker in out


def test_toon_output_is_figure_toon_and_reads_back(run, source, tmp_path):
    rc, out, err = run(["figure", source, "--to", "toon"])
    assert (rc, out, err) == (0, aa.figure_toon(SPEC), "")
    assert out == TOON and aa.parse_figure(out, input_format="toon") == SPEC
    path = tmp_path / "back.toon"
    path.write_text(out, encoding="utf-8")
    assert run(["figure", str(path), "--input-format", "toon", "--format", "toon"]) == (0, out, "")


@pytest.mark.parametrize("kind", ("tree", "checklist", "axis"))
def test_figure_template_toon(run, kind):
    rc, out, err = run(["figure-template", kind, "--format", "toon"])
    assert (rc, err) == (0, "") and out == aa.figure_toon(aa.figure_template(kind))
    assert run(["figure-template", kind]) == run(["figure-template", kind, "--format", "json"])
    assert run(["figure-template", kind, "--format", "yaml"])[0] == 2


def test_json_tree_input_format_toon(run, source, tmp_path):
    path = tmp_path / "figure.toon"
    path.write_text(aa._toon_codec().dumps(SPEC), encoding="utf-8")
    assert run(["json-tree", str(path), "--input-format", "toon", "--figure"]) == run(["json-tree", source, "--figure"])
    assert run(["json-tree", source, "--input-format", "toon"])[0] == 2
