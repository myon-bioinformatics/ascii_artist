"""🧰 Tooling: CI vendor-lock workflow, repository diagnostics, Pages screenshot capture and script entry points.

Shared fleet checks (locks, pins, setup-uv, vendor staging, Node parity) live in ``tests/test_fleet.py``; this file keeps the
repository's own CI, ``scripts/`` and Pages expectations. Browser dependencies are never imported here.
"""
import json, os, platform, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

import pytest

from scripts import ascii_artist_repository_diagnostics as diagnostics, capture_pages


from ascii_artist_cli_test_support import load_vendored


fleet = load_vendored("ascii_artist_fleet_check", "vendor/fleet_check.py")

ROOT = fleet.repo_root(__file__)


# ──── ci vendor lock: vendor-lock-only CI (no promote/update or legacy provenance projection) ────

WORKFLOW = ROOT / ".github/workflows/ci.yml"
VENDOR_SYNC_PIN = "main"  # 🔁 own sources follow main (2026-11-28)
TEST_JOB = "test"


def _workflow():
    import yaml

    return yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def test_ci_excludes_auto_vendor_updates_and_legacy_provenance():
    text = WORKFLOW.read_text(encoding="utf-8")
    forbidden = (
        "vendor_sync.py promote",
        "vendor_sync.py update",
        "sync_vendor_provenance",
        "provenance.json",
        "vendor-promotion.json",
        "vendor-mode",
        "verify-ghi",
    )
    for token in forbidden:
        assert token not in text
    ci = _workflow()
    assert {"push", "pull_request"} <= set(ci["on"])
    assert ci["on"]["schedule"] == [{"cron": "25 19 * * *"}, {"cron": "25 0-18,20-23 * * *"}]
    assert "workflow_dispatch" not in ci["on"]
    jobs = ci["jobs"]
    assert jobs["changes"]["if"] == "github.event_name != 'schedule'"
    assert jobs["follow-main"]["if"] == "github.event_name == 'schedule'"
    assert jobs["follow-main"]["permissions"] == {"contents": "write"}
    test = jobs[TEST_JOB]["steps"]
    assert jobs[TEST_JOB]["permissions"] == {"contents": "read"}
    # No resolve-vendor hop: the test matrix checks the checked-in copies itself and starts right after
    # change detection, with vendor-locked's gate; vendor-locked recreates the same bytes in parallel.
    assert "resolve-vendor" not in jobs
    assert jobs[TEST_JOB]["needs"] == ["changes", "follow-main"]
    assert jobs[TEST_JOB]["if"] == jobs["vendor-locked"]["if"]
    assert not any(s.get("uses", "").startswith("actions/download-artifact@") for s in test)
    assert not any("vendor_sync.py recreate" in s.get("run", "") for s in test)
    verify = next(i for i, s in enumerate(test) if s.get("name") == "Verify checked-in vendor copies")
    tests = [i for i, s in enumerate(test) if "pytest " in s.get("run", "")]
    assert tests and verify < min(tests)
    assert test[verify]["run"].splitlines() == [
        "python -S .vendor-sync-tools/tools/vendor_sync.py check --manifest vendor.lock.json"
    ]
    pins = [
        s["with"]["ref"]
        for s in test
        if s.get("with", {}).get("repository") == "myon-bioinformatics/myon-bioinformatics"
    ]
    assert pins == [VENDOR_SYNC_PIN]
    for steps in (test,):
        for step in steps:
            if step.get("uses", "").startswith("actions/checkout@"):
                assert step["with"]["persist-credentials"] == "false"
            assert not any(
                x in step.get("run", "") for x in ("|| true", "|| :", "set +e", "git push", "git commit", "gh pr")
            )
            assert "continue-on-error" not in step
    assert not any(x in text for x in ("secrets.", "VENDOR_UPDATE_TOKEN", "VENDOR_UPDATES_ENABLED", "GH_TOKEN"))


def test_locked_baseline_runs_without_candidate_snapshot():
    ci = _workflow()
    job = ci["jobs"]["vendor-locked"]
    assert job["permissions"] == {"contents": "read"}
    assert "continue-on-error" not in job
    assert job.get("needs") == ci["jobs"]["test"].get("needs")
    assert job.get("if") == ci["jobs"]["test"].get("if")
    matrix = job.get("strategy", {}).get("matrix", {})
    assert all(len(values) == 1 for values in matrix.values())
    steps = job["steps"]
    assert not any(
        command in s.get("run", "")
        for s in steps
        for command in ("vendor_sync.py update", "vendor_sync.py promote", "sync_vendor_provenance")
    )
    assert not any(s.get("uses", "").startswith("actions/download-artifact@") for s in steps)
    assert not any("vendor_sync.py check" in s.get("run", "") for s in steps)
    recreations = [i for i, s in enumerate(steps) if "vendor_sync.py recreate" in s.get("run", "")]
    assert len(recreations) == 1
    recreate = recreations[0]
    # recreate leaves exactly the lock's bytes, which the test matrix already runs the suite on.
    assert not any("pytest" in s.get("run", "") for s in steps)
    stage = next(i for i, s in enumerate(steps) if s.get("name") == "Stage canonical vendor evidence")
    assert recreate < stage
    assert steps[recreate]["shell"] == "bash"
    assert steps[recreate]["run"].splitlines() == [
        "python -S .vendor-sync-tools/tools/vendor_sync.py recreate --manifest vendor.lock.json",
    ]
    tool = next(s for s in steps if s.get("name") == "Fetch pinned shared vendor tool")
    assert tool["with"]["ref"] == VENDOR_SYNC_PIN
    for step in steps:
        assert "continue-on-error" not in step
        if step.get("uses", "").startswith("actions/checkout@"):
            assert step["with"]["persist-credentials"] == "false"
        if step.get("uses", "").startswith("actions/upload-artifact@"):
            assert step["with"]["name"].startswith("locked-")
            if step["with"]["name"].startswith(("locked-vendor-", "locked-junit-", "locked-controlled-")):
                assert step["if"] == "always()"
            assert step["with"]["if-no-files-found"] == "error"
    lock = next(s for s in steps if s.get("name") == "Preserve vendor lock used by this run")
    assert lock["with"]["path"] == "build/vendor-evidence-locked"


# ──── repository diagnostics: scripts/ascii_artist_repository_diagnostics.py ────

def _metadata_v1_record(**overrides):
    record = {
        "schema_version": "1.0",
        "repository": {"full_name": diagnostics.REPOSITORY},
        "head": {
            "sha": "b" * 40,
            "short_sha": "bbbbbbbb",
            "branch": "main",
            "timestamp": "2026-09-27T20:00:00+09:00",
            "subject": "test",
        },
        "measurements": {
            "github_reported_size_bytes": None,
            "working_tree_bytes": 1,
            "release_artifact_bytes": None,
        },
        "tooling": {"python": "3.12"},
        "generated_at": "2026-09-27T21:00:00+09:00",
    }
    head_overrides = overrides.pop("head", None)
    record.update(overrides)
    if head_overrides:
        record["head"] = {**record["head"], **head_overrides}
        record["head"]["short_sha"] = record["head"]["sha"][:8]
    diagnostics.GH_IDENTITY.validate_repository_metadata(record)
    return record


class RepositoryDiagnosticsTests(unittest.TestCase):
    def test_vendor_provenance_matches_bytes(self):
        rows = fleet.check_lock(ROOT)  # every lock row: placed bytes match its blob SHA and SHA-256
        self.assertLessEqual({"vendor/github_public_resolver.py", "vendor/gh_identity.py"}, rows.keys())

    def test_write_outputs_roundtrips_metadata(self):
        record = _metadata_v1_record()
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            diagnostics, "build_record", return_value=record
        ):
            out = Path(tmp) / "site"
            payload = diagnostics.write_outputs(out, probe=False)
            self.assertEqual(payload["resolver"]["status"], "not_checked")
            self.assertEqual(json.loads((out / "repository-diagnostics.jsonl").read_text(encoding="utf-8")), record)
            self.assertEqual(json.loads((out / "repository-diagnostics.json").read_text(encoding="utf-8"))["metadata"], record)
            html = (out / diagnostics.HTML_NAME).read_text(encoding="utf-8")
            self.assertIn('<link rel="icon" type="image/png" href="./favicon.png">', html)
            # ♻️ ./icon.png and ./favicon.png come from CaChereCyCle when Pages is built; no copy is written here
            self.assertFalse((out / "favicon.png").exists() or (out / "icon.png").exists())

    def test_page_is_the_shared_self_contained_renderer(self):
        html = diagnostics.page_html()
        self.assertIn("<title>myon-bioinformatics/ascii_artist repository diagnostics</title>", html)
        self.assertNotIn("cdn.jsdelivr.net", html)
        self.assertNotIn('<link rel="stylesheet"', html)
        self.assertIn("/* css/repository-diagnostics.css */", html)
        self.assertIn("global.RepositoryDiagnostics = api", html)
        self.assertIn('RepositoryDiagnostics.mount(document, "./repository-diagnostics.json");', html)

    def test_page_rejects_a_repository_name_that_is_not_owner_slash_name(self):
        with mock.patch.object(diagnostics, "REPOSITORY", '<repo & "quoted">'), self.assertRaises(ValueError):
            diagnostics.page_html()

    def test_generator_uses_gh_identity_without_sys_path_mutation(self):
        from scripts import ci_checks
        from scripts.ascii_artist_support import cli_args
        from ascii_artist_cli_test_support import run_cli

        ghi = diagnostics.GH_IDENTITY
        self.assertIs(ci_checks._cli_args, cli_args)
        self.assertIs(run_cli, cli_args.run_cli)
        self.assertIs(ghi, cli_args.load_vendored(
            "ascii_artist_vendor_gh_identity", ROOT / "vendor/gh_identity.py"))
        self.assertNotIn("_load_vendor", vars(diagnostics))
        path = Path(ghi.__file__)
        self.assertEqual(path.resolve(), (ROOT / "vendor/gh_identity.py").resolve())
        self.assertNotIn(str(ROOT / "vendor"), sys.path)

    def test_checkout_identity_equivalence_refs_and_detached_head(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "checkout"
            root.mkdir()

            def git(*args, env=None):
                return subprocess.check_output(["git", *args], cwd=root, env=env, text=True).strip()

            git("init", "-q")
            git("config", "user.name", "Metadata test")
            git("config", "user.email", "metadata@example.invalid")
            (root / "README.md").write_text("synthetic checkout\n", encoding="utf-8")
            git("add", "README.md")
            env = dict(
                os.environ,
                GIT_AUTHOR_DATE="2026-09-29T01:02:03+00:00",
                GIT_COMMITTER_DATE="2026-09-29T01:02:03+00:00",
            )
            git("commit", "-qm", "feat: synthetic 日本語", env=env)
            git("branch", "-M", "work")
            head = git("rev-parse", "HEAD")
            now = "2026-09-29T12:34:56Z"
            scenarios = [
                ({}, "work"),
                ({"GITHUB_REF_NAME": "99/merge"}, "99/merge"),
                ({
                    "GITHUB_HEAD_REF": "feature/example",
                    "GITHUB_REF_NAME": "99/merge",
                    "GITHUB_SHA": "d" * 40,
                    "REPOSITORY_DIAGNOSTICS_SHA": "c" * 40,
                }, "feature/example"),
            ]
            for context, branch in scenarios:
                with mock.patch.object(diagnostics, "ROOT", root):
                    record = diagnostics.build_record(context, generated_at=now)
                expected = diagnostics.GH_IDENTITY.repository_metadata(
                    root,
                    repository=diagnostics.REPOSITORY,
                    env=context,
                    generated_at=now,
                    measurements={"working_tree_bytes": len((root / "README.md").read_bytes())},
                    tooling={"python": platform.python_version()},
                )
                expected["head"]["branch"] = branch
                diagnostics.GH_IDENTITY.validate_repository_metadata(expected)
                self.assertEqual(record, expected)
                self.assertEqual(
                    json.loads(
                        json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                    ),
                    expected,
                )
            git("checkout", "--detach", "-q")
            with mock.patch.object(diagnostics, "ROOT", root):
                detached = diagnostics.build_record({}, generated_at=now)
                with self.assertRaises(ValueError):
                    diagnostics.build_record({}, generated_at="invalid timestamp")
            self.assertEqual(detached["head"]["branch"], "detached")
            self.assertEqual(detached["head"]["sha"], head)

            standalone = Path(tmp) / "standalone"
            standalone.mkdir()
            shutil.copyfile(ROOT / "vendor/gh_identity.py", standalone / "gh_identity.py")
            output = Path(tmp) / "output"
            env = os.environ.copy()
            for name in ("PYTHONPATH", "GITHUB_HEAD_REF", "GITHUB_REF_NAME"):
                env.pop(name, None)
            # The CLI emits UTF-8 JSON, including the Japanese commit subject.
            env["PYTHONIOENCODING"] = "utf-8"
            subprocess.run(
                [sys.executable, "-S", str(standalone / "gh_identity.py"), "repo-metadata",
                 "--root", str(root), "--repository", diagnostics.REPOSITORY,
                 "--output-dir", str(output)],
                cwd=tmp, env=env, check=True,
            )
            direct = json.loads((output / "repository-metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(direct["head"], detached["head"])
            self.assertEqual(json.loads((output / "repository-metadata.jsonl").read_text(encoding="utf-8")), direct)
            self.assertIsNone(direct["measurements"]["working_tree_bytes"])

    def test_payload_preserves_resolver_and_unsupported_ref_behavior(self):
        record = _metadata_v1_record(
            head={
                "sha": "b" * 40,
                "short_sha": "bbbbbbbb",
                "branch": "feature/example",
                "timestamp": "2026-09-29T01:02:03Z",
                "subject": "test",
            },
            generated_at="2026-09-29T01:02:03Z",
        )
        evidence = {"status": "not_checked"}
        with mock.patch.object(diagnostics.RESOLVER, "resolve_public_github", return_value=evidence) as resolver:
            payload = diagnostics.RESOLVER.diagnostics_payload(record, probe=False)
            resolver.assert_called_once_with(diagnostics.REPOSITORY, ref="feature/example", path="README.md", probe=False, opener=mock.ANY)
            self.assertIs(payload["metadata"], record)
            self.assertIs(payload["resolver"], evidence)
        detached = {**record, "head": {**record["head"], "branch": None}}
        self.assertEqual(diagnostics.RESOLVER.diagnostics_payload(detached)["resolver"]["reason"], "unsupported_ref")

    def test_diagnostics_delegates_tracked_bytes(self):
        with mock.patch.object(diagnostics.GH_IDENTITY, "git_tracked_file_bytes", return_value=3) as measure:
            self.assertEqual(diagnostics.build_record({})["measurements"]["working_tree_bytes"], 3)
            measure.assert_called_once_with(diagnostics.ROOT)
        self.assertFalse(hasattr(diagnostics, "_tracked_bytes"))

    def test_diagnostics_rejects_incomplete_inventory(self):
        with mock.patch.object(diagnostics.GH_IDENTITY, "git_ls_files",
                               return_value={"paths": ["partial"], "truncated": True}):
            with self.assertRaisesRegex(RuntimeError, "truncated"):
                diagnostics.build_record({})


# ──── pages capture: screenshot content and offscreen targets (scripts/capture_pages.py, no browser) ────

def test_status_grid_statistics_uses_canonical_numeric_summary():
    rows = capture_pages.status_grid_sample()["figure"]["data"]["matrix"]
    before = [row[:] for row in rows]
    assert capture_pages.status_grid_statistics(rows) == (("8条件", "56件", "72件"), 72)
    assert capture_pages.status_grid_statistics([[0, 0]]) == (("1条件", "0件", "2件"), 2)
    assert rows == before
    with pytest.raises(ValueError):
        capture_pages.status_grid_statistics([[1], [0, 1]])


def test_sample_uses_real_renderer_and_escapes_html(tmp_path):
    text = capture_pages.write_sample(tmp_path)
    assert "Request <&>" in text and "Parse" in text and "Render" in text and "Done" in text
    assert "( o.o )" in text
    html = (tmp_path / "ascii-output.html").read_text(encoding="utf-8")
    assert "Request &lt;&amp;&gt;" in html
    assert "Request <&>" not in html
    assert '<pre class="ui-output">' in html
    assert "/* css/themes/modern.css */" in html and "cdn.jsdelivr.net" not in html
    assert '<link rel="icon" type="image/png" href="./favicon.png">' in html
    assert '<link rel="apple-touch-icon" href="./icon.png">' in html
    assert 'src="./icon.png"' in html
    # ♻️ ./icon.png and ./favicon.png come from CaChereCyCle when Pages is built; no copy is written here
    assert not (tmp_path / "icon.png").exists() and not (tmp_path / "favicon.png").exists()


def test_diagram_fragment_does_not_embed_page_branding():
    artist = capture_pages.art
    spec = capture_pages.card_sample()
    fence = artist.flow_markdown(spec)
    body = "\n".join(fence.splitlines()[1:-1])
    fragment = artist.flow_fence_html(body)
    assert "<figure" in fragment
    assert "<html" not in fragment and "<body" not in fragment
    assert 'rel="icon"' not in fragment
    assert "docs/brand" not in fragment
    assert "favicon.png" not in fragment


def test_card_samples_use_canonical_renderer_and_preserve_boundaries(tmp_path):
    data = capture_pages.write_card_samples(tmp_path)
    assert len(data["sources"][0]["title"]) == 120
    assert data["sources"][0]["note"] == ""
    assert len(data["steps"][0]["note"]) == 240
    for theme in ("github-like", "modern"):
        document = (tmp_path / f"flow-{theme}.html").read_text(encoding="utf-8")
        assert document == capture_pages.art.flow_document(data, theme=theme)
        assert '<script>' not in document and '<link ' not in document
        assert '&lt;script&gt;not executable&lt;/script&gt;' in document
        assert '<style>' in document
    assert len(capture_pages.CARD_CAPTURES) == 4


def test_axis_samples_use_canonical_renderer_and_no_new_page():
    artist = capture_pages.art
    for direction in ("ltr", "rtl"):
        spec = capture_pages.axis_sample(direction)
        fragment = artist.figure_html(artist.make_figure("axis", **spec))
        assert len(spec["tick_labels"]) == spec["ticks"] + 1
        assert len(spec["regions"]) == len(spec["legend"]) == 2
        for theme in ("github-like", "modern"):
            document = capture_pages.axis_document(spec, theme)
            assert fragment in document
            assert '<script' not in document and '<link ' not in document
    assert len(set(capture_pages.AXIS_CAPTURES)) == 8


def test_geometry_checks_have_no_local_implementation():
    # BrowserTestKit owns the geometry contracts and their unit tests.
    assert not hasattr(capture_pages, "contains_box")
    assert not hasattr(capture_pages, "assert_in_view")
    assert not hasattr(capture_pages, "ThreadingHTTPServer")
    assert not hasattr(capture_pages, "SimpleHTTPRequestHandler")


def test_capture_server_start_failure_cannot_reuse_complete_receipt(tmp_path, monkeypatch):
    from types import ModuleType

    site, results = tmp_path / "site", tmp_path / "results"
    site.mkdir()
    results.mkdir()
    (results / "evidence.json").write_text('{"stage": "complete"}', encoding="utf-8")
    metadata = {"head": {"sha": "abc", "timestamp": "commit-time"}, "generated_at": "build-time"}
    (site / "repository-diagnostics.json").write_text(json.dumps({"metadata": metadata}), encoding="utf-8")

    # Fail at the provider boundary; actual HTTP lifecycle belongs to BTK's CI.
    btk = ModuleType("btk")
    btk.serve_static = mock.Mock(side_effect=OSError("fixture bind failed"))
    playwright = ModuleType("playwright.sync_api")
    playwright.expect = mock.Mock()
    playwright.sync_playwright = mock.Mock()
    btklib = ModuleType("btklib")
    btklib.platform_adapter = mock.Mock()
    for module in (btk, playwright, btklib):
        monkeypatch.setitem(sys.modules, module.__name__, module)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(capture_pages, "write_sample", mock.Mock())
    monkeypatch.setattr(capture_pages, "write_card_samples", mock.Mock())

    with pytest.raises(OSError, match="fixture bind failed"):
        capture_pages.capture(site, results, "abc")
    btk.serve_static.assert_called_once_with(site)
    playwright.sync_playwright.assert_not_called()
    receipt = json.loads((results / "evidence.json").read_text(encoding="utf-8"))
    assert receipt["stage"] == "failed" and receipt["sha"] == "abc"
    assert receipt["captures"] == [] and receipt["error"] == "fixture bind failed"


def test_minimal_diagnostics_reuses_renderers_and_preserves_source_data():
    from pswlib import page as pagelib
    from pswlib.forms import stat_tiles
    from pswlib.parts import table
    from pswlib.theme import core_css

    sample = capture_pages.composition_sample()
    mutations = sample["mutations"]
    assert mutations["rows"] == [
        ["ファイル名", 1, 0, 0, 0], ["関数名", 0, 1, 0, 0],
        ["cwdのみ", 0, 0, 1, 0], ["環境変数名", 0, 0, 0, 2]]
    assert mutations["stats"] == [
        ["ルートのみ変更", "PASS", "相対パス変更: 0 / 内容変更: 0"],
        ["組合せ変異", "PASS", "相対パス変更: 1 / 内容変更: 1"]]
    assert sample["provenance"] == {
        "kind": "illustrative",
        "note": "提示資料の状態・件数を使った表示例です。現在のCI結果を示すものではありません。",
    }
    figures = sample["figures"]
    assert {key: value["kind"] for key, value in figures.items()} == {
        "ci": "diagram", "setup": "diagram", "inspection": "axis",
        "schedule": "axis", "responsibility": "diagram", "relations": "panel",
        "currency": "diagram"}
    original = json.dumps(sample, ensure_ascii=False)
    with mock.patch.object(capture_pages.art, "figure_html", wraps=capture_pages.art.figure_html) as render:
        fragment = capture_pages.composition_fragment(sample)
        assert render.call_count == len(figures) + len(figures["relations"]["data"]["figures"])
        for figure in figures.values():
            render.assert_any_call(figure)
    for figure in figures.values():
        assert capture_pages.art.figure_html(figure) in fragment
        assert capture_pages.art.parse_figure_json(json.dumps(figure)) == figure
    assert table(mutations["headers"], mutations["rows"],
                    row_headers=True, caption=mutations["caption"]) in fragment
    assert stat_tiles(mutations["stats"]) in fragment
    for theme in ("github-like", "modern"):
        document = capture_pages.composition_document(sample, theme)
        assert document == pagelib.render_document(
            title=sample["title"], theme=theme, trusted_html=fragment,
            css=core_css(theme=theme) + pagelib.page_fragment_css(fragment))
        assert '<script' not in document and '<link ' not in document
        assert sample["provenance"]["note"] in document
    assert json.dumps(sample, ensure_ascii=False) == original


def test_svg_coverage_uses_fixture_order_even_when_the_survivors_are_readable():
    spec = capture_pages.composition_sample()["figures"]["schedule"]["data"]
    labels = capture_pages._axis_labels(spec)
    assert labels == ["T0", "T1", "T2", "T3", "保存地点", "A · 計画", "B · 異常", "異常検出", "C · 再実行"]
    items = [{"label": label} for label in labels]
    receipt = {"count": len(items), "items": items, "status": "pass"}
    capture_pages._assert_svg_labels(receipt, labels)
    for changed in (
        {"items": items[:-1], "count": len(items) - 1},
        {"items": items[::-1]},
        {"items": items[:-1] + [items[0]]},
        {"count": len(items) + 1},
        {"status": "unsupported"},
        {"status": "fail"},
    ):
        with pytest.raises(AssertionError):
            capture_pages._assert_svg_labels({**receipt, **changed}, labels)


def test_composition_fixture_is_fresh_and_does_not_depend_on_cwd(tmp_path, monkeypatch):
    expected = capture_pages.composition_sample()
    changed = capture_pages.composition_sample()
    changed["figures"]["ci"]["data"]["nodes"][0]["label"] = "changed"
    changed["mutations"]["rows"][0][1] = 99
    monkeypatch.chdir(tmp_path)
    assert capture_pages.composition_sample() == expected


@pytest.mark.parametrize("fault", ["missing-diagram-node", "invalid-axis-range"])
def test_composition_rejects_invalid_figures_through_canonical_validator(fault):
    sample = capture_pages.composition_sample()
    if fault == "missing-diagram-node":
        sample["figures"]["ci"]["data"]["edges"][0]["target"] = "missing"
    else:
        sample["figures"]["inspection"]["data"]["max"] = 0
    with pytest.raises(ValueError):
        capture_pages.composition_document(sample, "modern")


def test_composition_escapes_fixture_captions():
    from html import escape

    sample = capture_pages.composition_sample()
    unsafe = '<script>alert("fixture & input")</script>'
    sample["title"] = unsafe
    sample["description"] = unsafe
    sample["provenance"]["note"] = unsafe
    for theme in ("github-like", "modern"):
        document = capture_pages.composition_document(sample, theme)
        assert unsafe not in document
        assert document.count(escape(unsafe)) >= 3
        assert "<script" not in document


def test_fixed_inputs_do_not_restore_an_examples_cli():
    fixtures = ROOT / "tests" / "fixtures"
    assert (fixtures / "minimal-diagnostics.toon").is_file()
    assert not list(fixtures.rglob("*.py"))
    capture_source = (ROOT / "scripts" / "capture_pages.py").read_text(encoding="utf-8")
    assert "from examples" not in capture_source
    assert "import examples" not in capture_source


def test_pages_lane_requires_original_card_axis_composition_and_status_grid_evidence():
    import yaml

    workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
    captures = ("ascii-output.png", "repository-diagnostics.png",
                *capture_pages.CARD_CAPTURES, *capture_pages.AXIS_CAPTURES,
                *capture_pages.COMPOSITION_CAPTURES, *capture_pages.STATUS_GRID_CAPTURES)
    assert len(captures) == len(set(captures)) == 22
    assert set(capture_pages.STATUS_GRID_CAPTURES) == {
        f"status-grid-{theme}-{width}.png"
        for theme in ("github-like", "modern") for width in (320, 1280)}
    assert set(capture_pages.COMPOSITION_CAPTURES) == {
        f"composition-{theme}-{width}.png"
        for theme in ("github-like", "modern") for width in (320, 1280)}
    # Fixture-only changes must run the same capture lanes on both events.
    config = yaml.load(workflow, Loader=yaml.BaseLoader)
    # Independent lanes on separate runners: together exactly the 22 captures, none shared, and each
    # lane's own receipt is validated against its own list before any tree is published.
    lanes = {row["lane"]: row["captures"].split(",") for row in config["jobs"]["build"]["strategy"]["matrix"]["include"]}
    assert lanes == {lane: list(names) for lane, names in capture_pages.LANES.items()}
    assert sorted(name for names in lanes.values() for name in names) == sorted(captures)
    assert config["jobs"]["build"]["strategy"]["fail-fast"] == "false"
    steps = {step.get("name", step.get("uses")): step for step in config["jobs"]["build"]["steps"]}
    capture = steps["Assert ASCII, card flows, axes and diagnostics, then capture"]
    assert capture["env"]["LANE"] == "${{ matrix.lane }}"
    assert capture["run"] == 'python scripts/capture_pages.py --sha "$EXPECTED_SHA" --lane "$LANE"'
    validate = steps["Validate required images and canonical receipt"]
    assert validate["env"]["CAPTURES"] == "${{ matrix.captures }}"
    assert '--expect chromium --captures "$CAPTURES"' in validate["run"]
    assert steps["Preserve all available Pages evidence"]["with"]["name"] == "repository-diagnostics-pages-${{ matrix.lane }}"
    assert config["jobs"]["deploy"]["needs"] == "build"
    for event in ("push", "pull_request"):
        paths = config["on"][event]["paths"]
        assert "scripts/capture_pages.py" in paths
        assert "tests/fixtures/**" in paths
        assert not any(path.startswith("examples/") for path in paths)


# ──── script entry points: callable argv survives integration with the shared page renderer ────

def test_diagnostics_main_accepts_explicit_argv(tmp_path):
    with mock.patch.object(diagnostics, "write_outputs") as write:
        diagnostics.main([str(tmp_path)])
    write.assert_called_once_with(tmp_path)


def test_capture_main_accepts_explicit_argv_without_removed_web_ui(tmp_path):
    site, results = tmp_path / "site", tmp_path / "results"
    with mock.patch.object(capture_pages, "capture") as capture:
        capture_pages.main(["--site", str(site), "--results", str(results), "--sha", "abc123"])
    capture.assert_called_once_with(site.resolve(), results.resolve(), "abc123", None)


def test_capture_main_preserves_cli_default_argv(tmp_path):
    with mock.patch("sys.argv", ["capture_pages.py", "--sha", "abc123"]), mock.patch.object(capture_pages, "capture") as capture:
        capture_pages.main()
    capture.assert_called_once_with((capture_pages.ROOT / "_site").resolve(), (capture_pages.ROOT / "test-results/pages").resolve(), "abc123", None)


if __name__ == "__main__":
    unittest.main()


def test_scheduled_checks_use_resulting_revision_not_event_sha():
    ci = _workflow()
    jobs = ci["jobs"]
    ref = "${{ github.event_name != 'schedule' && github.sha || needs.follow-main.outputs.result-commit-sha }}"
    for name in ("vendor-locked", "test", "python-result-parity", "portability"):
        job = jobs[name]
        assert "follow-main" in job["needs"]
        checkout = next(step for step in job["steps"] if step.get("uses", "").startswith("actions/checkout@"))
        assert checkout["with"]["ref"] == ref
    for name in ("vendor-locked",):
        steps = jobs[name]["steps"]
        verify = next(step for step in steps if step.get("name") == "Verify scheduled checkout tree")
        assert not any("Reject" in step.get("name", "") for step in steps)
        assert verify["if"] == "github.event_name == 'schedule'"
        assert verify["uses"] == "myon-bioinformatics/myon-bioinformatics/.github/actions/scheduled-checkout@main"
        assert verify["with"] == {"commit-sha": "${{ needs.follow-main.outputs.result-commit-sha }}",
                                  "tree-sha": "${{ needs.follow-main.outputs.result-tree-sha }}"}
    for name in ("test", "python-result-parity", "runtime", "portability", "pages-after-follow"):
        assert "needs.follow-main.result == 'success'" in jobs[name]["if"]
    runtime = jobs["runtime"]["with"]
    assert runtime["checkout-ref"] == "${{ needs.follow-main.outputs.result-commit-sha }}"
    assert runtime["checkout-tree"] == "${{ needs.follow-main.outputs.result-tree-sha }}"
    pages = jobs["pages-after-follow"]
    assert pages["uses"] == "./.github/workflows/pages.yml"
    assert "needs.follow-main.outputs.result-commit-sha != github.sha" in pages["if"]
    assert pages["with"] == {
        "checkout-ref": "${{ needs.follow-main.outputs.result-commit-sha }}",
        "checkout-tree": "${{ needs.follow-main.outputs.result-tree-sha }}",
    }
    import yaml
    page = yaml.load((ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    assert set(page["on"]["workflow_call"]["inputs"]) == {"checkout-ref", "checkout-tree"}
    assert set(page["jobs"]) == {"build", "deploy"}
    for name in ("build",):
        steps = page["jobs"][name]["steps"]
        assert steps[0]["with"]["ref"] == "${{ inputs.checkout-ref || github.event.pull_request.head.sha || github.sha }}"
        assert steps[0]["id"] == "checkout"
        assert steps[1]["name"] == "Verify scheduled Pages checkout tree"
        assert steps[1]["if"] == "inputs.checkout-ref != '' || inputs.checkout-tree != ''"
        assert steps[1]["uses"] == "myon-bioinformatics/myon-bioinformatics/.github/actions/scheduled-checkout@main"
        assert steps[1]["with"] == {"commit-sha": "${{ inputs.checkout-ref }}", "tree-sha": "${{ inputs.checkout-tree }}"}
    for step in page["jobs"]["build"]["steps"]:
        if "EXPECTED_SHA" in step.get("env", {}):
            assert step["env"]["EXPECTED_SHA"] == "${{ inputs.checkout-ref || github.event.pull_request.head.sha || github.sha }}"
    assert jobs["follow-main"]["with"]["junit-report"] == "true"


def test_ci_runner_uses_canonical_checked_execution(tmp_path):
    from runpy import run_path
    import subprocess
    import pytest
    module = run_path(str(ROOT / "scripts/ci_checks.py"))
    cli = module["_cli_args"]
    assert Path(cli.__file__).resolve() == ROOT / "vendor/cli_args.py"
    assert "_run" not in module
    result = cli.run_command(cli.Command([sys.executable, "-c", "print('ok')"]),
                             cwd=tmp_path, check=True, capture=True)
    assert result.stdout.strip() == "ok"
    with pytest.raises(subprocess.CalledProcessError) as failure:
        cli.run_command(cli.Command([sys.executable, "-c", "raise SystemExit(7)"]),
                        cwd=tmp_path, check=True)
    assert failure.value.returncode == 7


def test_internal_capture_inputs_are_constructed_without_json_sidecar(monkeypatch):
    def unexpected_read(*args, **kwargs):
        pytest.fail("internal capture scenario read a JSON fixture")

    monkeypatch.setattr(capture_pages, "_fixture", unexpected_read)
    assert "Request <&>" in capture_pages.sample_output()
    cards = capture_pages.card_sample()
    axis = capture_pages.axis_sample("rtl")
    grid = capture_pages.status_grid_sample()
    cards["sources"][0]["title"] = "mutated"
    axis["tick_labels"].clear()
    grid["figure"]["data"]["matrix"][0][0] = 9
    assert len(capture_pages.card_sample()["sources"][0]["title"]) == 120
    assert len(capture_pages.axis_sample("rtl")["tick_labels"]) == 4
    fresh = capture_pages.status_grid_sample()
    data = capture_pages.art.validate_figure(fresh["figure"])["data"]
    assert len(data["matrix"]) == 8
    assert all(row == [0] + [1] * 7 + [0] for row in data["matrix"])
    assert sum(row.count(1) for row in data["matrix"]) == 56
    assert len(data["row_labels"]) == 8 and len(data["column_labels"]) == 9
    assert [len(label) for label in fresh["long_column_labels"][:2]] == [32, 32]
    assert not (ROOT / "tests/fixtures/capture-scenarios.json").exists()
