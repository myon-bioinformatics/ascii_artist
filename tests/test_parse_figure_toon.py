"""parse_figure: JSON or TOON input, and every docs TOON example read through the vendored toon_format."""
import hashlib
import os
import shutil
import subprocess
import venv
import zipfile
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import ascii_artist as aa  # noqa: E402

FENCE = re.compile(r"^~~~toon[^\n]*\n(.*?)^~~~", re.S | re.M)
TREE = "tree:\n  title: Plan\n  nodes[1]:\n    - label: Root\n"


def docs_toon_examples():
    """The figures; a ``blocks`` fence is a working screen of PySaiyanWeBoo, checked in test_ui_mock.py."""
    return [(path.name, body) for path in sorted((ROOT / "docs").glob("*.md"))
            for body in FENCE.findall(path.read_text(encoding="utf-8")) if not body.startswith("blocks[")]


def test_every_docs_toon_example_parses_and_renders():
    examples = docs_toon_examples()
    assert len(examples) >= 20
    for name, body in examples:
        spec = aa.parse_figure(body, input_format="toon")
        assert spec["kind"] == body.split(":", 1)[0].strip(), name
        assert aa.figure_html(spec).startswith("<"), name


def test_fence_form_envelope_form_and_bytes_agree():
    expected = aa.make_figure("tree", title="Plan", nodes=[{"label": "Root"}])
    envelope = 'schema: ascii-artist-figure/1\nkind: tree\ndata:\n  title: Plan\n  nodes[1]:\n    - label: Root\n'
    assert aa.parse_figure(TREE, input_format="toon") == expected
    assert aa.parse_figure(TREE.encode("utf-8"), input_format="toon") == expected
    assert aa.parse_figure(envelope, input_format="toon") == expected


def test_json_input_is_parse_figure_json():
    source = json.dumps(aa.figure_template("prompt"))
    assert aa.parse_figure(source) == aa.parse_figure(source, input_format="json") == aa.parse_figure_json(source)
    with pytest.raises(ValueError, match="toon applies to TOON input only"):
        aa.parse_figure(source, toon=object())


def test_a_caller_supplied_codec_is_used():
    seen = []

    class Codec:
        @staticmethod
        def loads(text, *, strict):
            seen.append((text, strict))
            return {"prompt": {"title": "T", "steps": ["S"]}}

    assert aa.parse_figure("anything", input_format="toon", toon=Codec)["kind"] == "prompt"
    assert seen == [("anything", True)]


@pytest.mark.parametrize("source, kwargs, message", [
    (TREE, {"input_format": "yaml"}, "invalid figure input format"),
    (None, {"input_format": "toon"}, "must be UTF-8 TOON"),
    pytest.param("x" * (256 * 1024 + 1), {"input_format": "toon"}, "exceeds 256KiB", id="oversize-toon"),
    (b"\xff: 1", {"input_format": "toon"}, "UTF-8"),
    ("tree:\n  title: A\n  title: B\n", {"input_format": "toon"}, "uplicate"),
    ("flow: 1\naxis: 2\n", {"input_format": "toon"}, "unexpected or missing figure fields"),
    ("nope:\n  title: A\n", {"input_format": "toon"}, "unexpected or missing figure fields"),
])
def test_bad_toon_input(source, kwargs, message):
    with pytest.raises(ValueError, match=message):
        aa.parse_figure(source, **kwargs)


def test_missing_or_broken_provider(monkeypatch, tmp_path):
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)
    monkeypatch.setattr(aa, "_TOON_PROVIDERS", (str(tmp_path / "missing" / "__init__.py"),))
    monkeypatch.setattr(aa, "_TOON_INSTALLED_NAME", "_ascii_artist_toon_absent")
    with pytest.raises(RuntimeError, match="vendor/toon_format"):
        aa.parse_figure(TREE, input_format="toon")
    broken = tmp_path / "broken" / "__init__.py"
    broken.parent.mkdir()
    broken.write_text("raise ImportError('broken codec')\n", encoding="utf-8")
    monkeypatch.setattr(aa, "_TOON_PROVIDERS", (str(broken),))
    with pytest.raises(ImportError, match="broken codec"):
        aa.parse_figure(TREE, input_format="toon")
    assert aa._TOON_MODULE not in sys.modules


def test_the_codec_loads_privately_from_the_locked_vendor_copy():
    aa.parse_figure(TREE, input_format="toon")
    module = sys.modules[aa._TOON_MODULE]
    assert Path(module.__file__).resolve() == ROOT / "vendor" / "toon_format" / "__init__.py"
    lock = json.loads((ROOT / "vendor.lock.json").read_text(encoding="utf-8"))
    entries = [e for e in lock["files"] if e["destination"].startswith("vendor/toon_format/")]
    assert {e["repository"] for e in entries} == {"toon-format/toon-python"}
    assert sorted(p.name for p in (ROOT / "vendor" / "toon_format").iterdir() if p.is_file()) == sorted(
        e["destination"].rsplit("/", 1)[1] for e in entries)
    for entry in entries:
        assert hashlib.sha256((ROOT / entry["destination"]).read_bytes()).hexdigest() == entry["sha256"]


class FalsyCodec:
    """A codec object whose truth value is false; it must still be used."""

    def __bool__(self):
        return False

    def loads(self, text, *, strict):
        return {"prompt": {"title": "Falsy", "steps": ["S"]}}


def test_a_falsy_caller_codec_is_still_used():
    assert aa.parse_figure("anything", input_format="toon", toon=FalsyCodec())["data"]["title"] == "Falsy"


def test_the_installed_location_beside_ascii_artist_is_found(monkeypatch, tmp_path):
    installed = tmp_path / "_ascii_artist_toon"
    shutil.copytree(ROOT / "vendor" / "toon_format", installed)
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)
    monkeypatch.setattr(aa, "_TOON_PROVIDERS", (str(tmp_path / "vendor" / "toon_format" / "__init__.py"),
                                               str(installed / "__init__.py")))
    assert aa.parse_figure(TREE, input_format="toon")["kind"] == "tree"
    assert Path(sys.modules[aa._TOON_MODULE].__file__).resolve() == (installed / "__init__.py").resolve()
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)


def run_pip(python, *arguments, cwd):
    return subprocess.run([str(python), "-m", "pip", *arguments], capture_output=True, text=True, cwd=cwd)


def build_wheel(python, source, out):
    """pip wheel. An isolated build fetches setuptools; without it, use a local copy or the environment's own."""
    base = ["wheel", "--no-deps", "-w", str(out), str(source)]
    attempts = [base]
    links = Path("/usr/share/python-wheels")
    if links.is_dir():
        attempts.append(["wheel", "--no-deps", "--no-index", "--find-links", str(links), "-w", str(out), str(source)])
    attempts.append(["wheel", "--no-deps", "--no-build-isolation", "-w", str(out), str(source)])
    errors = []
    for arguments in attempts:
        result = run_pip(python, *arguments, cwd=out)
        if result.returncode == 0:
            return sorted(out.glob("ascii_artist_dev-*.whl"))[0]
        errors.append(result.stderr[-2000:])
    pytest.fail("could not build the wheel:\n" + "\n".join(errors))


@pytest.fixture(scope="module")
def built_toon_wheel(tmp_path_factory):
    """Build once; each test installs into its own fresh target."""
    tmp_path = tmp_path_factory.mktemp("toon-wheel")
    source = tmp_path / "source"
    source.mkdir()
    for name in ("pyproject.toml", "ascii_artist.py", "README.md"):
        shutil.copy2(ROOT / name, source / name)
    shutil.copytree(ROOT / "vendor" / "toon_format", source / "vendor" / "toon_format")
    (source / "docs").mkdir()
    shutil.copy2(ROOT / "docs" / "ui-mock-screens.md", source / "docs" / "ui-mock-screens.md")
    # uv's test environment has no pip; a stdlib venv brings its own through ensurepip.
    builder = tmp_path / "builder"
    venv.EnvBuilder(with_pip=True).create(builder)
    python = builder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    dist = tmp_path / "dist"
    dist.mkdir()
    wheel = build_wheel(python, source, dist)
    return python, wheel


def test_an_installed_wheel_reads_toon(tmp_path, built_toon_wheel):
    python, wheel = built_toon_wheel
    with zipfile.ZipFile(wheel) as archive:
        names = set(archive.namelist())
        assert archive.read("_ascii_artist_manuscripts/ui-mock-screens.md") == (ROOT / "docs" / "ui-mock-screens.md").read_bytes()
        assert {name for name in names if name.startswith("_ascii_artist_manuscripts/")} == {
            "_ascii_artist_manuscripts/ui-mock-screens.md"}
    for name in ("ascii_artist.py", "_ascii_artist_toon/__init__.py", "_ascii_artist_toon/_decoder.py",
                 "_ascii_artist_toon/LICENSE"):
        assert name in names, name
    target = tmp_path / "installed"
    install = run_pip(python, "install", "--no-deps", "--no-index", "--target", str(target), str(wheel), cwd=tmp_path)
    assert install.returncode == 0, install.stderr
    script = ("import ascii_artist as aa, sys, hashlib\n"
              "spec = aa.parse_figure(sys.argv[1], input_format='toon')\n"
              "print(spec['kind'], spec['data']['title'])\n"
              "print(aa._toon_codec().__file__)\n"
              "print(hashlib.sha256(aa.ui_mock_catalog_bytes()).hexdigest())\n")
    env = {**os.environ, "PYTHONPATH": str(target), "PYTHONDONTWRITEBYTECODE": "1"}
    run = subprocess.run([sys.executable, "-c", script, TREE], capture_output=True, text=True, cwd=tmp_path, env=env)
    assert run.returncode == 0, run.stderr
    kind, provider, catalog_sha = run.stdout.splitlines()
    assert kind == "tree Plan"
    assert catalog_sha == hashlib.sha256((ROOT / "docs" / "ui-mock-screens.md").read_bytes()).hexdigest()
    assert Path(provider).resolve() == (target / "_ascii_artist_toon" / "__init__.py").resolve()


def test_an_installed_copy_elsewhere_on_sys_path_is_found(monkeypatch, tmp_path):
    elsewhere = tmp_path / "elsewhere"
    shutil.copytree(ROOT / "vendor" / "toon_format", elsewhere / "_ascii_artist_toon")
    monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)
    monkeypatch.setattr(aa, "_TOON_PROVIDERS", ())
    monkeypatch.syspath_prepend(str(elsewhere))
    try:
        assert aa.parse_figure(TREE, input_format="toon")["kind"] == "tree"
        loaded = Path(sys.modules[aa._TOON_MODULE].__file__).resolve()
        assert loaded == (elsewhere / "_ascii_artist_toon" / "__init__.py").resolve()
    finally:
        monkeypatch.delitem(sys.modules, aa._TOON_MODULE, raising=False)


def test_an_installed_wheel_leaves_a_top_level_toon_format_alone(tmp_path, built_toon_wheel):
    python, wheel = built_toon_wheel
    target = tmp_path / "installed"
    # Someone else's top-level toon_format sits in the same place the wheel installs into.
    fake = target / "toon_format"
    fake.mkdir(parents=True)
    (fake / "__init__.py").write_text('MARKER = "someone else"\n\ndef loads(*args, **kwargs):\n'
                                      '    raise AssertionError("the other toon_format was used")\n', encoding="utf-8")
    before = hashlib.sha256((fake / "__init__.py").read_bytes()).hexdigest()
    install = run_pip(python, "install", "--no-deps", "--no-index", "--target", str(target), str(wheel), cwd=tmp_path)
    assert install.returncode == 0, install.stderr
    assert hashlib.sha256((fake / "__init__.py").read_bytes()).hexdigest() == before
    script = ("import sys, toon_format, ascii_artist as aa\n"
              "print(toon_format.MARKER, toon_format.__file__)\n"
              "print(aa.parse_figure(sys.argv[1], input_format='toon')['kind'])\n"
              "print(aa._toon_codec().__file__)\n"
              "print('toon_format' in sys.modules, sorted(n for n in sys.modules if n in ('_ascii_artist_toon', '_ascii_artist_toon_format')))\n")
    env = {**os.environ, "PYTHONPATH": str(target), "PYTHONDONTWRITEBYTECODE": "1"}
    run = subprocess.run([sys.executable, "-c", script, TREE], capture_output=True, text=True, cwd=tmp_path, env=env)
    assert run.returncode == 0, run.stderr
    marker, kind, provider, modules = run.stdout.splitlines()
    assert marker.split()[0:2] == ["someone", "else"]
    assert Path(marker.split()[2]).resolve() == (fake / "__init__.py").resolve()
    assert kind == "tree"
    assert Path(provider).resolve() == (target / "_ascii_artist_toon" / "__init__.py").resolve()
    # Loaded under the private name; the installed package name itself is not registered.
    assert modules == "True ['_ascii_artist_toon_format']"


# ──── 📜 writing TOON: figure_toon, figure_markdown(body="toon"), fence readers, json_tree ────

def figure_sources():
    """Every kind's template, every docs TOON example and every figure fixture, as validated specs."""
    specs = [(kind, aa.figure_template(kind)) for kind in aa.FIGURE_KINDS]
    specs += [(name, aa.parse_figure(body, input_format="toon")) for name, body in docs_toon_examples()]
    for path in sorted((ROOT / "tests" / "fixtures").glob("*.toon")):
        try:
            specs.append((path.name, aa.parse_figure(path.read_bytes(), input_format="toon")))
        except ValueError:
            pass  # not a figure envelope
    return specs


def test_figure_toon_round_trips_every_template_docs_example_and_fixture():
    specs = figure_sources()
    assert len(specs) >= 40
    for name, spec in specs:
        text = aa.figure_toon(spec)
        # a kind with a hyphen is a quoted key, as the TOON spec writes it
        assert text.endswith("\n") and text.split(":", 1)[0].strip('"') == spec["kind"], name
        assert aa.parse_figure(text, input_format="toon") == spec, name
        assert aa.figure_toon(aa.parse_figure(text, input_format="toon")) == text, name


def test_figure_toon_keeps_random_numbers():
    import random
    rng = random.Random()
    values = sorted(rng.randint(1, 9) * 10 ** -rng.randint(1, 12) for _ in range(6))
    spec = aa.make_figure("axis", schema=aa.AXIS_SCHEMA, title="ε", min=0, max=values[-1] * 2, rows=[
        {"label": "v", "markers": [{"value": value, "label": f"{value!r}"} for value in values]}])
    back = aa.parse_figure(aa.figure_toon(spec), input_format="toon")
    assert back == spec
    assert [m["value"] for m in back["data"]["rows"][0]["markers"]] == values


def test_figure_toon_refuses_what_does_not_read_back():
    class Lossy:
        loads = staticmethod(lambda text, *, strict: {"tree": {"title": "Other", "nodes": [{"label": "R"}]}})
        dumps = staticmethod(lambda value: "tree: {}\n")

    with pytest.raises(ValueError, match="round-trip through TOON"):
        aa.figure_toon(aa.figure_template("tree"), toon=Lossy)
    with pytest.raises(ValueError):
        aa.figure_toon({"kind": "tree"})


def test_figure_markdown_toon_body_and_both_fence_bodies_render():
    for kind in aa.FIGURE_KINDS:
        spec = aa.figure_template(kind)
        bodies = {fmt: aa.figure_markdown(spec, body=fmt).split("\n", 1)[1].rsplit("```", 1)[0]
                  for fmt in aa.FIGURE_INPUT_FORMATS}
        assert aa.figure_markdown(spec) == aa.figure_markdown(spec, body="json")
        assert bodies["toon"] == aa.figure_toon(spec)
        assert aa.figure_fence_html(bodies["toon"]) == aa.figure_fence_html(bodies["json"]) == aa.figure_html(spec)
        assert aa.figure_fence_html(bodies["toon"].encode("utf-8")) == aa.figure_html(spec)
    text = aa.figure_fence_renderer("text")
    assert text(aa.figure_toon(aa.figure_template("tree"))) == aa.figure_text(aa.figure_template("tree"))
    with pytest.raises(ValueError, match="invalid figure fence body"):
        aa.figure_markdown(aa.figure_template("tree"), body="yaml")
    odd = aa.make_figure("tree", title="a\u2028b", nodes=[{"label": "R"}])
    with pytest.raises(ValueError, match="U\\+2028"):
        aa.figure_markdown(odd, body="toon")
    assert "\\u2028" in aa.figure_markdown(odd)
    with pytest.raises(ValueError, match="unexpected or missing figure fields"):
        aa.figure_fence_html("not a figure")


def test_json_tree_reads_toon_like_the_same_json():
    spec = aa.figure_template("checklist")
    toon = aa._toon_codec().dumps(spec)
    assert aa.json_tree(toon, input_format="toon") == aa.json_tree(json.dumps(spec))
    assert aa.json_tree(toon.encode("utf-8"), input_format="toon", validator=aa.validate_figure)
    with pytest.raises(ValueError, match="invalid tree input format"):
        aa.json_tree(toon, input_format="yaml")
    with pytest.raises(ValueError, match="uplicate"):
        aa.json_tree("a: 1\na: 2\n", input_format="toon")

def test_json_tree_figure_uses_nested_toon_without_json_source():
    samples = [
        ("""text-art:
  art: json-tree
  data:
    名前: りんご
    色[2]: 赤,緑
  charset: ascii
""", {"名前": "りんご", "色": ["赤", "緑"]}, "ascii"),
        ("""text-art:
  art: json-tree
  data:
    本:
      題: 星の地図
      ページ: 240
      貸出中: false
      返却日: null
    棚[2]: A-3,B-1
""", {"本": {"題": "星の地図", "ページ": 240, "貸出中": False, "返却日": None},
       "棚": ["A-3", "B-1"]}, "unicode"),
    ]
    import html
    for text, data, charset in samples:
        figure = aa.parse_figure(text, input_format="toon")
        actual = figure["data"]["data"]
        assert json.dumps(actual, ensure_ascii=False) == json.dumps(data, ensure_ascii=False)
        expected = aa.json_tree(json.dumps(data, ensure_ascii=False), charset=charset)
        assert aa.figure_text(figure) == expected
        assert html.escape(expected) in aa.figure_html(figure)
        assert aa.figure_fence_html(text) == aa.figure_html(figure)
        rewritten = aa.figure_toon(figure)
        assert "source:" not in rewritten
        assert aa.parse_figure(rewritten, input_format="toon") == figure
    for data in (None, False, 7, 0.125, "true", [], {}, [1, True, None, "1", 0.5]):
        figure = aa.make_figure("text-art", art="json-tree", data=data)
        assert aa.figure_text(figure) == aa.json_tree(json.dumps(data))
        assert aa.parse_figure(aa.figure_toon(figure), input_format="toon") == figure
    for args in ({"source": '{"a":1}'}, {"data": 1, "source": "1"}, {"data": {1: "a"}},
                 {"data": (1, 2)}, {"data": float("nan")}, {"data": float("inf")},
                 {"data": "\ud800"}, {"data": "x" * 262145}, {"data": [0] * 4097},
                 {"data": [0] * 201}):
        with pytest.raises(ValueError):
            aa.make_figure("text-art", art="json-tree", **args)
    with pytest.raises(ValueError, match="uplicate"):
        aa.parse_figure("text-art:\n  art: json-tree\n  data:\n    a: 1\n    a: 2\n", input_format="toon")
