"""Optional full Mermaid provider; core stdlib renderer never needs Node."""
import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

import pytest

import ascii_artist as aa


def test_full_mermaid_uses_pinned_local_cli_and_keeps_stderr_separate():
    with patch("shutil.which", return_value="/installed/mermaid"), patch(
        "subprocess.run",
        side_effect=[
            subprocess.CompletedProcess([], 0, "13.0.0\n", ""),
            subprocess.CompletedProcess([], 0, "┌─┐\n│A│\n└─┘\n", "provider warning\n"),
        ],
    ) as run:
        result = aa.render_mermaid("flowchart LR\nA-->B", charset="ascii", width=60)
    assert result == aa.MermaidOutput("┌─┐\n│A│\n└─┘\n", "provider warning\n", "ascii", aa.MERMAID_VERSION)
    args, kwargs = run.call_args
    assert args == (["/installed/mermaid", "render", "-", "--format", "ascii", "--warnings",
                     "--charset", "ascii", "--color", "never", "--width", "60"],)
    assert kwargs["input"] == "flowchart LR\nA-->B"
    assert kwargs["capture_output"] and kwargs["encoding"] == "utf-8"
    assert "shell" not in kwargs or kwargs["shell"] is False


@pytest.mark.parametrize("source,kwargs", [
    ("", {}), ("\x00", {}), ("A", {"format": "html"}), ("A", {"charset": "ansi"}),
    ("A", {"width": 0}), ("A", {"width": True}), ("A", {"format": "svg", "width": 40}),
    ("A", {"format": "svg", "charset": "ascii"}), ("A", {"timeout": float("inf")}),
])
def test_full_mermaid_rejects_invalid_arguments_without_starting_process(source, kwargs):
    with patch("subprocess.run") as run, pytest.raises(ValueError):
        aa.render_mermaid(source, **kwargs)
    run.assert_not_called()


def test_full_mermaid_rejects_missing_wrong_version_failure_and_timeout():
    with patch("shutil.which", return_value=None), pytest.raises(RuntimeError, match="not found"):
        aa.render_mermaid("flowchart LR\nA")
    with patch("shutil.which", return_value="/installed/mermaid"), patch(
        "subprocess.run", return_value=subprocess.CompletedProcess([], 0, "12.4.1\n", "")
    ) as run, pytest.raises(RuntimeError, match="expected Mermaid 13.0.0"):
        aa.render_mermaid("flowchart LR\nA")
    assert run.call_count == 1
    for code in (1, 2):
        with patch("shutil.which", return_value="/installed/mermaid"), patch("subprocess.run", side_effect=[
            subprocess.CompletedProcess([], 0, aa.MERMAID_VERSION, ""),
            subprocess.CompletedProcess([], code, "do not return partial output", "diagnostic"),
        ]), pytest.raises(RuntimeError, match="diagnostic"):
            aa.render_mermaid("malformed")
    with patch("shutil.which", return_value="/installed/mermaid"), patch(
        "subprocess.run", side_effect=subprocess.TimeoutExpired("mermaid", 1)
    ), pytest.raises(RuntimeError, match="timed out"):
        aa.render_mermaid("flowchart LR\nA", timeout=1)


# Exact minimal working examples, one per 13.0.0 first-party diagram package.
# Kept as independent input texts (the upstream parser owns their semantics).
SOURCES = {
    'agentflow': 'agentflow\nA --> B',
    'architecture': 'architecture-beta\n service a(server)[A]\n service b(database)[B]\n a:R -- L:b',
    'block': 'block-beta\ncolumns 2\n A B\n A --> B',
    'c4': 'C4Context\nPerson(a, "Alice")\nSystem(b, "System")\nRel(a,b,"Uses")',
    'class': 'classDiagram\nA <|-- B',
    'cynefin': 'cynefin-beta',
    'er': 'erDiagram\nA ||--o{ B : owns',
    'eventmodeling': 'eventmodeling\n tf 01 ui View\n tf 02 cmd Submit\n tf 03 evt Recorded',
    'flowchart': 'flowchart LR\nA[開始] --> B[終了]',
    'gantt': 'gantt\n dateFormat YYYY-MM-DD\n section Tasks\n A: a, 2026-01-01, 2d',
    'gitgraph': 'gitGraph\n commit\n branch dev\n checkout dev\n commit',
    'info': 'info',
    'ishikawa': 'ishikawa-beta\n Delay\n  Process\n   Queue\n  Equipment',
    'journey': 'journey\n title Work\n section Stage\n A: 5: Me',
    'json': 'json\n{"name":"A","children":[1,2]}',
    'kanban': 'kanban\n col[Todo]\n  a[Task]',
    'mindmap': 'mindmap\n root((Start))\n  A\n  B',
    'packet': 'packet-beta\n 0-7: "A"\n 8-15: "B"',
    'pie': 'pie\n "A" : 2\n "B" : 3',
    'quadrant': 'quadrantChart\n title A\n x-axis Low --> High\n y-axis Low --> High\n A: [0.5,0.5]',
    'radar': 'radar-beta\n axis a["A"], b["B"], c["C"]\n curve p["P"]{1,2,3}',
    'railroad': 'railroad-ebnf-beta\nA = "x" ;',
    'requirement': 'requirementDiagram\nrequirement r {\n id: 1\n text: hold\n risk: low\n verifymethod: test\n}',
    'sankey': 'sankey-beta\n A,B,2\n B,C,1',
    'sequence': 'sequenceDiagram\n A->>B: Hello',
    'state': 'stateDiagram-v2\n [*] --> A\n A --> [*]',
    'timeline': 'timeline\n title Work\n 2026 : Start',
    'treemap': 'treemap-beta\n "Group"\n  "A": 1\n  "B": 2',
    'treeview': 'treeView\n root\n  A\n  B',
    'usecase': 'usecase\n actor Visitor\n Enter(Enter room)\n Visitor --> Enter',
    'venn': 'venn\n set A["Apples"]\n set B["Berries"]\n union A,B["Fruit"]',
    'wardley': 'wardley\n anchor Reader [0.9, 0.8]\n component Book [0.6, 0.4]\n Reader -> Book',
    'xychart': 'xychart-beta\n x-axis [A,B,C]\n y-axis 0 --> 4\n bar [1,2,3]',
    'zenuml': 'zenuml\n Alice->John: Hello',
}


@pytest.mark.skipif(not os.environ.get("ASCII_ARTIST_MERMAID"), reason="Optional installed Mermaid 13.0.0 CLI")
@pytest.mark.parametrize("name,source", SOURCES.items())
def test_full_mermaid_all_builtin_diagrams(name, source):
    executable = os.environ["ASCII_ARTIST_MERMAID"]
    for format, charset in (("ascii", "unicode"), ("ascii", "ascii"), ("svg", "unicode")):
        result = aa.render_mermaid(source, executable=executable, format=format, charset=charset)
        direct = subprocess.run([executable, "render", "-", "--format", format, "--warnings",
                                 *(["--charset", charset, "--color", "never"] if format == "ascii" else [])],
                                input=source, encoding="utf-8", capture_output=True, check=True, timeout=30)
        assert result.text and result.text == direct.stdout, name
        assert result.warnings == direct.stderr
        if format == "svg":
            assert ElementTree.fromstring(result.text).tag == "{http://www.w3.org/2000/svg}svg"


@pytest.mark.skipif(not os.environ.get("ASCII_ARTIST_MERMAID"), reason="Optional installed Mermaid 13.0.0 CLI")
def test_full_mermaid_actual_existing_cli_and_rejection():
    executable = os.environ["ASCII_ARTIST_MERMAID"]
    program = Path(aa.__file__)
    command = [sys.executable, "-S", str(program), "mermaid-render", "--executable", executable]
    source = "flowchart LR\n A[開始] --> B[終了]"
    for charset in ("ascii", "unicode"):
        result = subprocess.run([*command, "--charset", charset, "--width", "60"],
                                input=source, encoding="utf-8", capture_output=True, check=True, timeout=30)
        assert "開始" in result.stdout and "終了" in result.stdout
        assert result.stdout == aa.render_mermaid(source, executable=executable, charset=charset, width=60).text
    result = subprocess.run(command, input="not a mermaid diagram", encoding="utf-8", capture_output=True, timeout=30)
    assert result.returncode != 0 and not result.stdout and result.stderr
