"""Fleet contracts through the parent's shared checks (vendor/fleet_check.py): locks, pins, CI setup, benchmark, Node entry."""
import hashlib, json, os, re, shutil, sys, tomllib, unittest
from pathlib import Path

import pytest


from ascii_artist_cli_test_support import load_vendored


fleet = load_vendored("ascii_artist_fleet_check", "vendor/fleet_check.py")


ROOT = fleet.repo_root(__file__)
PARENT_WORKFLOW_PIN = "main"  # 🔁 own sources follow main (2026-11-28)
# Node sources and the shared checks stay on accepted upstream commits with exact bytes.
ACCEPTED = {
    "vendor/py_launch.cjs",
    "vendor/fleet_check.py",
}  # 🔁 locked destinations; they follow main
SETUP_UV = "astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951"
JOBS = {
    ("ci.yml", "resolve-vendor"): "3.15",
    ("ci.yml", "test"): "${{ matrix.python-version }}",
    ("ci.yml", "vendor-locked"): "${{ matrix.python-version }}",
    ("pages.yml", "checks"): "3.15",
    ("pages.yml", "build"): "3.15",
    ("ci.yml", "portability"): "3.12",
}
EXPECTED_REPORTS = [f"junit-py3.{v}/pytest-3.{v}.xml" for v in (12, 15)]
TOOL, ENV_VAR = "ascii_artist.py", "ASCII_ARTIST_PYTHON"
CASES = {
    **{f"tree-invalid-{i}-{charset}": (["tree", "Root", "valid", item, "--charset", charset], "", 2)
       for i, item in enumerate(["", "a\nb", "a\rb", "a\r\nb"]) for charset in ["unicode", "ascii"]},
    "help": (["--help"], "", 0),
    "square": (["square", "3", "--char", "ü"], "", 0),
    "box-stdin": (["box", "--style", "rounded"], "こんにちは\nhi\n", 0),
    "convert-render": (["convert", "--from", "outline", "--to", "render"], "# A\n## B\n", 0),
    "no-command": ([], "", 2),
    "bogus": (["--bogus"], "", 2),
    "bad-input": (["convert", "--from", "json", "--to", "dot"], "{", 2),
    "missing-file": (["box", "no-such-file.txt"], "", 1),
}
# The primary test job provisions Node 26; standalone runtime/portability jobs deliberately lack it and skip.
needs_node = pytest.mark.skipif(fleet.node(ci_jobs=("test",)) is None, reason="Node 26+ not available")


_PARENT_BINDINGS = {
    "vendor/py_launch.cjs": (fleet.PARENT, "tools/py_launch.cjs"),
    "vendor/fleet_check.py": (fleet.PARENT, "tools/fleet_check.py"),
    "vendor/myon-bioinformatics-LICENSE": (fleet.PARENT, "LICENSE"),
    "AGENTS.md": (fleet.PARENT, "templates/agents/ascii_artist.md"),  # 📜 written for this repository in the parent
}


def _check_vendor_bindings(root):
    # The shared check validates every placed row. Its sources= argument instead
    # freezes membership for each named upstream, which is not this contract.
    entries = json.loads((root / "vendor.lock.json").read_text(encoding="utf-8"))["files"]
    folded = {row["destination"].casefold() for row in entries}
    assert len(folded) == len(entries), "duplicate vendor destination (case-insensitive)"
    rows = fleet.check_lock(root)
    for where, origin in _PARENT_BINDINGS.items():
        assert where in rows, f"missing vendor binding: {where}"
        assert (rows[where]["repository"], rows[where]["source"]) == origin, where


def test_vendor_lock_matches_checked_in_bytes_and_accepted_commits():
    _check_vendor_bindings(ROOT)


@pytest.mark.parametrize("variant", ["extra", "missing-license", "wrong-source", "duplicate", "case-collision", "wrong-bytes"])
def test_vendor_binding_scope(tmp_path, variant):
    shutil.copytree(ROOT / "vendor", tmp_path / "vendor")
    shutil.copy2(ROOT / "AGENTS.md", tmp_path / "AGENTS.md")
    lock = tmp_path / "vendor.lock.json"
    data = json.loads((ROOT / "vendor.lock.json").read_text(encoding="utf-8"))
    files = data["files"]
    license_row = next(row for row in files if row["destination"] == "vendor/myon-bioinformatics-LICENSE")
    if variant == "extra":
        destination = "vendor/independent-helper.txt"
        content = b"additional independently locked file"
        (tmp_path / destination).write_bytes(content)
        files.append({**license_row, "source": "docs/independent-helper.txt", "destination": destination,
                      "blob_sha": hashlib.sha1(b"blob %d\0" % len(content) + content).hexdigest(),
                      "sha256": hashlib.sha256(content).hexdigest()})
    elif variant == "missing-license":
        files.remove(license_row)
    elif variant == "wrong-source":
        license_row["source"] = "NOTICE"
    elif variant == "duplicate":
        files.append(dict(license_row))
    elif variant == "case-collision":
        files.append({**license_row, "destination": license_row["destination"].upper()})
    elif variant == "wrong-bytes":
        (tmp_path / license_row["destination"]).write_bytes(b"changed license")
    lock.write_text(json.dumps(data), encoding="utf-8")
    if variant == "extra":
        _check_vendor_bindings(tmp_path)
    elif variant in ("duplicate", "case-collision"):
        with pytest.raises(AssertionError, match="duplicate vendor destination"):
            _check_vendor_bindings(tmp_path)
    else:
        with pytest.raises(AssertionError):
            _check_vendor_bindings(tmp_path)


def test_every_action_is_pinned_by_full_sha_with_a_version_comment():
    assert fleet.check_actions(ROOT)


def test_parent_workflow_references_use_reviewed_rollout_commit():
    assert set(fleet.parent_refs(ROOT, skip=(".vendor-sync-tools",))) == {PARENT_WORKFLOW_PIN}


def test_project_and_lock_declare_python312_without_runtime_dependencies():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    # pyproject and uv.lock agree on the floor, and the runtime matrix starts there (shared check).
    assert fleet.python_floor(ROOT, job="test", workflow="ci.yml") == ("3.12", ["3.12", "3.15"])
    assert project["project"]["dependencies"] == []


def test_supported_runtime_versions_keep_existing_os_coverage():
    block = fleet.workflow_job(ROOT, "runtime")
    assert "reusable-stdlib-runtime.yml@main" in block
    assert "github.event_name != 'pull_request'" in block
    assert """'["3.12"]'""" in block
    assert """'["3.12","3.15"]'""" in block
    assert '{"os":"windows-latest","python":"3.15"}' in block
    assert '{"os":"macos-latest","python":"3.15"}' in block
    for job in ("runtime", "portability", "test"):
        assert "python -S -m unittest discover -s tests -p test_ascii_artist.py -v" in fleet.workflow_job(ROOT, job)
    portability = fleet.workflow_job(ROOT, "portability")
    selector = "github.event_name == 'schedule' && github.event.schedule == '25 19 * * *'"
    matrix_line = next(line for line in portability.splitlines() if "include: ${{" in line)
    assert selector in matrix_line
    daily_lanes, push_lanes = map(json.loads, re.findall(r"'(\[.*?\])'", matrix_line))
    assert [(lane["os"], lane["suffix"]) for lane in push_lanes] == [
        ("windows-latest", ""), ("windows-latest", "-contracts"),
    ]
    assert daily_lanes == push_lanes + [{"os": "macos-latest", "suffix": "", "pytest-args": ""}]
    # Explicit selected modules and default discovery minus exactly those modules.
    contracts = push_lanes[1]["pytest-args"].split()
    assert contracts == ["tests/test_ascii_artist_cli.py", "tests/test_parse_figure_toon.py"]
    assert all((ROOT / path).is_file() for path in contracts)
    assert push_lanes[0]["pytest-args"].split() == [f"--ignore={path}" for path in contracts]
    assert 'if: matrix.suffix == \'\'' in portability
    assert 'name: junit-portability-${{ matrix.os }}${{ matrix.suffix }}' in portability
    assert 'path: reports/portability-${{ matrix.os }}${{ matrix.suffix }}.xml' in portability
    assert '--junitxml=reports/portability-${{ matrix.os }}${{ matrix.suffix }}.xml ${{ matrix.pytest-args }}' in portability
    scheduled_os = ["windows-latest", "macos-latest"]
    extra_line = next(line for line in block.splitlines() if "extra-runners:" in line)
    assert selector in extra_line
    daily_extra, push_extra = map(json.loads, re.findall(r"'(\[.*?\])'", extra_line))
    assert daily_extra == [{"os": os_name, "python": "3.15"} for os_name in scheduled_os]
    assert push_extra == daily_extra[:1]
    assert 'python-version: "3.12"' in portability
    assert portability.index("python -S -m unittest") < portability.index("scripts/ci_checks.py sync-env")


@pytest.mark.parametrize("workflow,name", JOBS, ids=["/".join(key) for key in JOBS])
def test_selected_python_is_ready_before_any_python_or_uv_command(workflow, name):
    save_cache = "save-cache: ${{ github.event_name == 'push' && github.ref == 'refs/heads/main' }}"
    if name == "portability":
        save_cache = "save-cache: ${{ github.event_name == 'push' && github.ref == 'refs/heads/main' && matrix.suffix == '' }}"
    fleet.workflow_job(ROOT, name, workflow, setup=SETUP_UV, inputs=(
        'version: "latest"', f'python-version: "{JOBS[workflow, name]}"', "activate-environment: true", "enable-cache: true",
        save_cache,  # only main and one Windows lane write
        "prune-cache: true"))


@pytest.mark.skipif(not (ROOT / ".vendor-sync-tools/tools/vendor_stage.py").is_file(), reason="requires the workflow full-SHA parent checkout")
def test_vendor_staging_commands_stage_locked_bytes_and_fail_closed():
    commands = fleet.vendor_staging(ROOT)
    assert all("--kind" not in command for command in commands)


def test_compatibility_matrix_and_required_report_identities_are_preserved():
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert 'python-version: ["3.12", "3.15"]' in text
    block = fleet.workflow_job(ROOT, "failure-identity")
    line = next(line for line in block.splitlines() if "expected-reports:" in line)
    scopes = [json.loads(value) for value in re.findall(r"'(\[[^']*\])'", line)]
    portability = [
        "junit-portability-windows-latest/portability-windows-latest.xml",
        "junit-portability-windows-latest-contracts/portability-windows-latest-contracts.xml",
        "junit-portability-macos-latest/portability-macos-latest.xml",
    ]
    candidate = ["junit-follow-main-{0}/follow-main-junit.xml"]
    assert scopes == [
        candidate, [], EXPECTED_REPORTS + portability + candidate,
        EXPECTED_REPORTS, portability[:2], EXPECTED_REPORTS + portability,
        EXPECTED_REPORTS + portability[:2],
    ]
    # A scheduled candidate report has its own attempt-specific identity.
    assert "needs.follow-main.outputs.tested-commit-sha != ''" in line
    assert "needs.follow-main.outputs.result-commit-sha != github.sha" in line
    assert line.count("github.run_attempt") == 2
    assert "junit-report: true" in fleet.workflow_job(ROOT, "follow-main")
    assert "github.event_name == 'pull_request'" in line
    assert "github.event_name == 'schedule'" in line
    assert "needs.changes.result == 'success'" in line
    assert "needs.changes.outputs.product_changed == 'false'" in line
    assert 'artifact-pattern: "junit-*"' in block


def _assert_sentinel_gate(job):
    # 🐺 Err-o-RoadRunner watches each Linux lane's one suite run; 🎭 NagoyAction gates the declared propositions on its observation.
    deps, facts = ".test-deps/sentinel", "build/sentinel/sentinel-facts.json"
    junit = "build/test-results/pytest-${{ matrix.python-version }}.xml"
    suite = f"python -m pytest -q --junitxml={junit}"
    observed = "        if: ${{ !cancelled() && hashFiles('build/sentinel/sentinel-facts.json') != '' }}"
    steps = job.split("\n      - ")
    run = next(i for i, step in enumerate(steps) if "          " + suite in step.splitlines())
    folded = lambda step: " ".join(line.strip() for line in step.split("        run: >-\n", 1)[1].splitlines() if line.startswith("          "))
    assert folded(steps[run]) == (  # default --exit-mode child: the step's exit code is pytest's
        f"python -S {deps}/erroroadrunner/erroroadrunner.py run --timeout 300 --summary"
        f" --junit {junit} --report-json build/sentinel/sentinel.json --facts-json {facts}"
        ' --require "finishes=timed_out == false" --require "not_hung=hung == false"'
        f' --expect "keeps_talking=longest_silence_seconds < 120" -- {suite}')
    assert "          PYTHONPATH: build/shared\n          FAILURE_EVIDENCE_DIR: build/controlled-failure\n" in steps[run]
    gate, keep, raw = steps[run + 1], steps[run + 2], steps[run + 3]
    assert observed in gate.splitlines() and "continue-on-error" not in gate
    assert folded(gate) == (
        f"python -S {deps}/nagoyaction/nagoyaction.py role-report {facts} --observation run={facts}"
        ' --scope "${{ github.run_id }}/attempt-${{ github.run_attempt }}/py${{ matrix.python-version }}"'
        f" --onto-source {deps}/onto/onto.py --pyth-source {deps}/pythdragoras/pythlib/conditions.py"
        f" --saka-source {deps}/sakanalytics/sakalib/metrics.py --report build/sentinel/role-report.json")
    # Not junit-*: the collector's expected reports and artifact pattern stay exact.
    for expected in ("uses: actions/upload-artifact@", observed.strip(), "          name: sentinel-py${{ matrix.python-version }}",
                     "          path: build/sentinel/", "          if-no-files-found: error", "          retention-days: 14"):
        assert expected in keep
    assert raw.startswith("name: Preserve raw JUnit\n        if: always()\n") and f"          path: {junit}\n" in raw
    providers = {}
    for step in steps[:run]:
        if f"          path: {deps}/" in step:
            providers[step.split("          repository: ", 1)[1].splitlines()[0]] = step
    assert sorted(providers) == [f"myon-bioinformatics/{name}" for name in (
        "Err-o-RoadRunner", "NagoyAction", "ONTO", "PythDRagoras", "SakAnalytics")]
    for step in providers.values():  # 🔁 own sources follow main; only the files the two commands load
        for expected in ("          ref: main", "          sparse-checkout: |", "          sparse-checkout-cone-mode: false",
                         "          persist-credentials: false"):
            assert expected in step.splitlines()


def test_suite_runs_under_the_sentinel_and_its_propositions_gate_the_job():
    job = fleet.workflow_job(ROOT, "test")
    _assert_sentinel_gate(job)
    assert ".test-deps/" in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "    timeout-minutes: 30\n" in job and "    runs-on: ubuntu-latest\n" in job
    gate_if = ("      - name: Gate the suite observation on its declared propositions\n"
               "        if: ${{ !cancelled() && hashFiles('build/sentinel/sentinel-facts.json') != '' }}")
    for old, new in (
            (' --require "not_hung=hung == false"', ""),
            ("run --timeout 300 --summary", "run --timeout 300 --summary --exit-mode signal"),
            (gate_if, gate_if + "\n        continue-on-error: true"),
            ("--observation run=build/sentinel/sentinel-facts.json", "--observation run=build/other.json"),
            ("name: sentinel-py${{ matrix.python-version }}", "name: junit-sentinel-py${{ matrix.python-version }}"),
            ("          python -m pytest -q --junitxml=build/test-results/pytest-${{ matrix.python-version }}.xml\n",
             "          python -m pytest -q --junitxml=build/test-results/pytest-${{ matrix.python-version }}.xml || true\n"),
            ("          FAILURE_EVIDENCE_DIR: build/controlled-failure\n", ""),
            ("repository: myon-bioinformatics/PythDRagoras\n          ref: main", "repository: myon-bioinformatics/PythDRagoras\n          ref: v1")):
        mutated = job.replace(old, new)
        assert mutated != job, old
        with pytest.raises((AssertionError, StopIteration)):
            _assert_sentinel_gate(mutated)


def test_locked_baseline_and_pages_venv_sync_are_preserved():
    locked = fleet.workflow_job(ROOT, "vendor-locked")
    assert re.search(r"python-version:\s*\n\s*- '3\.12'", locked)
    # The baseline regenerates the locked bytes and keeps their evidence; the suite runs once, in the test matrix.
    assert "vendor_sync.py recreate --manifest vendor.lock.json" in locked
    assert "name: locked-vendor-lock-py${{ matrix.python-version }}" in locked
    assert "pytest" not in locked and "setup-node" not in locked
    helper = (ROOT / "scripts" / "ci_checks.py").read_text(encoding="utf-8")
    assert '"uv", "sync", "--locked"' in helper and "GITHUB_PATH" in helper
    for name in ("checks", "build"):
        block = fleet.workflow_job(ROOT, name, "pages.yml")
        assert "uv pip install" not in block and "python -m pip" not in block
        expected_cmd = "scripts/ci_checks.py sync-env --group dev" if name == "checks" else "scripts/ci_checks.py sync-env --no-dev --group pages --group browser --playwright"
        assert expected_cmd in block
    assert "playwright" in helper
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["dependency-groups"]["browser"] == ["playwright>=1.64.0"]
    assert "if: github.ref == 'refs/heads/main'" in fleet.workflow_job(ROOT, "deploy", "pages.yml")


def test_incorrect_layers_fail_without_success_json_under_optimization():
    patch = """
import ascii_artist
reference = types.ModuleType('guard_reference')
reference.diagram = ascii_artist.diagram
reference._topological_layers = ascii_artist._topological_layers
sys.modules['guard_reference'] = reference
g['subprocess'].check_output = lambda *a, **kw: b'from guard_reference import diagram, _topological_layers'
ascii_artist._topological_layers = lambda diagram: []
"""
    result = fleet.run_main(ROOT, "scripts/benchmark_dag_frontier.py", patch, optimized=True, timeout=30)
    assert result.returncode != 0, result.stdout
    assert "parity mismatch" in result.stderr
    assert result.stdout == ""


def test_ci_executes_node_parity_instead_of_skipping():
    floor = None if os.name == "nt" else 26
    assert "node-version: '26.15.1'" in fleet.workflow_job(ROOT, "test", node_floor=floor)


def test_no_per_tool_wrapper_and_readme_documents_the_direct_command():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"node vendor/py_launch.cjs --env-var {ENV_VAR} -- {TOOL}" in readme
    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    assert pkg["engines"]["node"] == ">=26"


@needs_node
@pytest.mark.parametrize("args,stdin,expected_rc", CASES.values(), ids=CASES)
def test_node_python_parity(args, stdin, expected_rc):
    via_node, via_python = fleet.node_parity(ROOT, TOOL, ENV_VAR, *args, input=stdin)
    assert via_python[0] == expected_rc
    assert via_node == via_python


@needs_node
def test_vendored_launcher_keeps_its_contract():
    fleet.launcher_contract(ROOT, ENV_VAR)


# 🧰 Scripts: 📝 each one describes itself and ⌨️ one that reads sys.argv declares its arguments (argparse /
# cli_args). Read with ast, never run; the portfolio's script catalog reads the same facts.

class ScriptsDescribeThemselves(unittest.TestCase):
    def test_every_script_has_a_description_and_declared_arguments(self):
        fleet.check_scripts(fleet.repo_root(__file__))

    def test_no_top_level_vendor_package_imports(self):
        # 📦 vendored modules load by path under a repo-unique name (cli_args README: Loading a vendored copy)
        self.assertEqual(fleet.check_no_vendor_package_imports(ROOT), [])

    def test_pull_request_ci_stays_quick(self):
        # ⏱ push limited to branches, superseded PR runs cancelled, every job timed (fleet_check.check_ci)
        fleet.check_ci(fleet.repo_root(__file__))

    def test_root_scripts_import_only_the_standard_library(self):
        root = fleet.repo_root(__file__)
        for path in sorted(root.glob("*.py")):
            if path.name != "conftest.py":
                fleet.check_imports(root, path.name)


def test_parity_and_actionlint_have_only_the_automatic_ci_entry():
    for name in ("python-result-parity.yml", "actionlint.yml"):
        assert not (ROOT / ".github/workflows" / name).exists()
    parity = fleet.workflow_job(ROOT, "python-result-parity")
    assert 'candidate-versions: "3.12"' in parity
    assert "compare-python-results@main" in parity
    lint = fleet.workflow_job(ROOT, "actionlint")
    assert "needs.changes.result != 'success'" in lint
    assert "needs.changes.outputs.workflow_changed != 'false'" in lint
    assert "reusable-actionlint.yml@main" in lint


def test_shared_failure_handoff_declarations():
    # Repository-specific expectations using the existing shared job reader.
    job = fleet.workflow_job(ROOT, "failure-identity")
    assert "    needs: [changes, follow-main, resolve-vendor, test, vendor-locked, actionlint, python-result-parity, runtime, portability, pages-after-follow]" in job
    assert "    if: ${{ !cancelled() && ((github.event_name != 'pull_request' || needs.changes.outputs.product_changed == 'true') && github.event.schedule != '25 0-18,20-23 * * *' || contains(needs.*.result, 'failure')) }}" in job
    assert "      producer-failed: ${{ contains(needs.*.result, 'failure') }}" in job
    assert "      contents: read" in job
    assert "      actions: read" in job


def test_canonical_ci_keeps_schedule_and_failure_evidence():
    import yaml
    ci = yaml.load((ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    jobs = ci["jobs"]
    assert ci["on"]["schedule"] == [{"cron": "25 19 * * *"}, {"cron": "25 0-18,20-23 * * *"}]
    assert "workflow_dispatch" not in ci["on"]
    assert jobs["changes"]["if"] == "github.event_name != 'schedule'"
    assert "github.event_name != 'schedule'" in jobs["actionlint"]["if"]
    assert jobs["follow-main"]["if"] == "github.event_name == 'schedule'"
    assert jobs["follow-main"]["permissions"] == {"contents": "write"}
    assert "scripts/ci_checks.py follow-main-check" in jobs["follow-main"]["with"]["check"]
    helper = (ROOT / "scripts" / "ci_checks.py").read_text(encoding="utf-8")
    assert "PYTHONPATH" in helper and "pytest" in helper
    assert {"runtime", "portability"} <= set(jobs["failure-identity"]["needs"])
    assert jobs["failure-identity"]["permissions"] == {"contents": "read", "actions": "read"}
    assert "runtime-log-handoff" not in jobs and "portability-identity" not in jobs
    assert jobs["failure-identity"]["with"]["producer-failed"] == "${{ contains(needs.*.result, 'failure') }}"
    assert jobs["failure-identity"]["with"]["commit-sha"] == "${{ github.event_name == 'schedule' && (needs.follow-main.outputs.result-commit-sha || needs.follow-main.outputs.tested-commit-sha) || (github.event_name != 'schedule' && (github.event.pull_request.head.sha || github.sha)) || '' }}"
    assert jobs["failure-identity"]["with"]["log-only"] == "${{ github.event_name == 'schedule' && needs.follow-main.result != 'success' && needs.follow-main.outputs.tested-commit-sha == '' }}"
    assert "follow-main" in jobs["failure-identity"]["needs"]
    assert "pages-after-follow" in jobs["failure-identity"]["needs"]
