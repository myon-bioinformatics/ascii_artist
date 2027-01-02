"""Portfolio #1246: exercise the canonical terminal figure CLI in a real pipe."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import ascii_artist as aa
import pytest

SGR = re.compile(r"\x1b\[[0-9;]*m")
BASE_COLOR = re.compile(r"\x1b\[(?:[349][0-7])(?:;[349][0-7])*m")


@pytest.fixture
def colored_terminal(tmp_path):
    spec = aa.make_figure(
        "terminal", title="ANSI監査", command="echo test",
        log=[
            {"time": "00:01", "actor": "system", "text": "日本語テスト ✓", "tone": "danger"},
            {"time": "00:02", "actor": "check", "text": "Unicode OK e\u0301", "tone": "success"},
        ],
        status=[{"key": "result", "value": "PASS", "tone": "success"}],
    )
    assert aa.validate_figure(spec) == spec
    path = tmp_path / "terminal.json"
    path.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    return spec, path


def cli(path, args, overrides):
    # Use a real captured subprocess, not an isatty mock or renderer substitute.
    env = {k: v for k, v in os.environ.items() if k not in ("NO_COLOR", "FORCE_COLOR", "COLORTERM", "TERM")}
    env.update({"TERM": "xterm", "PYTHONUTF8": "1", **overrides})
    result = subprocess.run([sys.executable, str(Path(aa.__file__).resolve()), "figure", str(path),
                             "--format", "ansi", *args], env=env, capture_output=True, check=False,
                            text=True, encoding="utf-8", errors="strict")
    # Universal newline transport is intentional on Windows; the retained text
    # and every ANSI control code are still compared exactly.
    assert (result.returncode, result.stderr) == (0, ""), (args, overrides, repr(result.stderr))
    return result.stdout


@pytest.mark.parametrize("args,env,level", [
    pytest.param([], {}, "16", id="default-ansi-pipe"),
    pytest.param(["--color", "never"], {"FORCE_COLOR": "1"}, "none", id="never-even-forced"),
    pytest.param(["--color", "auto"], {}, "none", id="auto-pipe"),
    pytest.param(["--color", "auto"], {"NO_COLOR": "1"}, "none", id="auto-no-color"),
    pytest.param(["--color", "auto"], {"NO_COLOR": "1", "FORCE_COLOR": "1"}, "none", id="auto-no-color-wins"),
    pytest.param(["--color", "auto"], {"TERM": "dumb", "FORCE_COLOR": "1"}, "none", id="auto-dumb-wins"),
    pytest.param(["--color", "auto"], {"FORCE_COLOR": "0"}, "none", id="auto-force-zero"),
    pytest.param(["--color", "auto"], {"FORCE_COLOR": "1"}, "16", id="auto-force-16"),
    pytest.param(["--color", "auto"], {"FORCE_COLOR": "1", "TERM": "xterm-256color"}, "256", id="auto-force-256"),
    pytest.param(["--color", "auto"], {"FORCE_COLOR": "1", "COLORTERM": "truecolor"}, "truecolor", id="auto-force-truecolor"),
    *[pytest.param(["--color", "always", "--color-depth", depth, "--theme", theme], {}, depth,
                  id=f"always-{depth}-{theme}")
      for depth in ("16", "256", "truecolor") for theme in ("light", "dark")],
])
def test_terminal_cli_ansi_environment(colored_terminal, args, env, level):
    spec, path = colored_terminal
    plain = aa.figure_text(spec) + "\n"
    assert cli(path, ["--color", "never"], {}) == plain
    actual = cli(path, args, env)
    context = (args, env, level, repr(actual))
    assert SGR.sub("", actual) == plain, context
    assert "日本語テスト ✓" in actual and "Unicode OK e\u0301" in actual, context
    if level == "none":
        assert not SGR.search(actual), context
    elif level == "16":
        assert BASE_COLOR.search(actual) and "\x1b[38;" not in actual, context
    elif level == "256":
        assert "\x1b[38;5;" in actual and "\x1b[38;2;" not in actual, context
    else:
        assert "\x1b[38;2;" in actual and "\x1b[38;5;" not in actual, context
