"""Declarative CI verification and build helpers for ascii_artist."""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


_cli_spec = importlib.util.spec_from_file_location("ascii_artist_ci_cli_args", ROOT / "vendor/cli_args.py")
_cli_args = importlib.util.module_from_spec(_cli_spec)
sys.modules[_cli_spec.name] = _cli_args
_cli_spec.loader.exec_module(_cli_args)


def _append_file(env_name: str, text: str) -> None:
    target = os.environ.get(env_name)
    if target:
        with open(target, "a", encoding="utf-8") as handle:
            handle.write(text)


def cmd_verify_ghi() -> int:
    path = ROOT / "vendor" / "gh_identity.py"
    module = _cli_args.load_vendored("enrolled_ghi", path)
    if not hasattr(module, "capabilities"):
        raise AssertionError(f"{path} missing capabilities attribute")
    return 0


def cmd_sync_env(*, groups: list[str], no_dev: bool, playwright: bool) -> int:
    cmd = ["uv", "sync", "--locked"]
    if no_dev:
        cmd.append("--no-dev")
    for group in groups:
        cmd.extend(["--group", group])
    cmd.extend(["--python", sys.executable])
    _cli_args.run_command(_cli_args.Command(cmd), cwd=ROOT, capture=False, check=True)
    venv_bin = (ROOT / ".venv").resolve() / ("Scripts" if os.name == "nt" else "bin")
    _append_file("GITHUB_PATH", f"{venv_bin}\n")
    if playwright:
        py = venv_bin / ("python.exe" if os.name == "nt" else "python")
        _cli_args.run_command(_cli_args.Command([str(py), "-m", "playwright", "install", "--with-deps", "--only-shell", "chromium"]), cwd=ROOT, capture=False, check=True)
    return 0


def cmd_fetch_xprobe(*, ref: str, dest: Path) -> int:
    target = (ROOT / dest) if not dest.is_absolute() else dest
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    url = f"https://raw.githubusercontent.com/myon-bioinformatics/xprobe/{ref}/xprobe.py"
    with urllib.request.urlopen(url, timeout=60) as response:
        tmp.write_bytes(response.read())
    tmp.replace(target)
    return 0


def cmd_verify_stdlib_import() -> int:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    import ascii_artist

    if ascii_artist.__name__ != "ascii_artist":
        raise AssertionError(f"unexpected module name: {ascii_artist.__name__!r}")
    return 0


def cmd_run_pytest(*, junitxml: Path) -> int:
    xml_path = (ROOT / junitxml) if not junitxml.is_absolute() else junitxml
    xml_path.parent.mkdir(parents=True, exist_ok=True)
    _cli_args.run_command(_cli_args.Command([sys.executable, "-m", "pytest", "-q", f"--junitxml={junitxml}"]), cwd=ROOT, capture=False, check=True)
    return 0


def cmd_follow_main_check() -> int:
    cmd_fetch_xprobe(ref="main", dest=Path("build/shared/xprobe.py"))
    runner_temp = Path(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir())
    junit_path = runner_temp / "follow-main-junit.xml"
    sep = os.pathsep
    existing = os.environ.get("PYTHONPATH", "")
    new_pp = f"build/shared{sep}{existing}" if existing else "build/shared"
    _cli_args.run_command(
        _cli_args.Command(["uv", "run", "--locked", "python", "-m", "pytest", "-q", f"--junitxml={junit_path}"]),
        cwd=ROOT, env=_cli_args.build_env({"PYTHONPATH": new_pp}), capture=False, check=True,
    )
    return 0


def cmd_build_pages() -> int:
    site_dir = ROOT / "_site"
    site_dir.mkdir(parents=True, exist_ok=True)
    _cli_args.run_command(
        _cli_args.Command([
            "python3",
            "-S",
            ".cacherecycle/cacherecycle.py",
            "sync",
            "icon.png=ascii_artist.icon",
            "favicon.png=ascii_artist.favicon",
            "icon-180.png=ascii_artist.icon@180:opaque",
            "icon-192.png=ascii_artist.icon@192:opaque",
            "icon-512.png=ascii_artist.icon@512:opaque",
            "--cache",
            "_site",
        ]),
        cwd=ROOT, capture=False, check=True,
    )
    (site_dir / ".cacherecycle.json").unlink(missing_ok=True)
    _cli_args.run_command(_cli_args.Command([sys.executable, "scripts/ascii_artist_repository_diagnostics.py", "_site"]), cwd=ROOT, capture=False, check=True)
    rendered = _cli_args.run_command(
        _cli_args.Command([
            sys.executable,
            "-m",
            "pysaiyanweboo",
            "--page",
            "docs/guide.page.json",
            "--run-steps",
            "--home-screen",
            "_site",
            "--repository",
            "myon-bioinformatics/ascii_artist",
        ]),
        cwd=ROOT, capture=True, check=True,
    ).stdout
    if "data-ui-back" not in rendered:
        raise AssertionError("Rendered _site/index.html missing data-ui-back")
    (site_dir / "index.html").write_text(rendered, encoding="utf-8")
    demos_dir = site_dir / "demos"
    demos_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "docs" / "evidence" / "browser.gif", demos_dir / "browser.gif")
    return 0


def cmd_summarize_pages_evidence() -> int:
    job_status = os.environ.get("JOB_STATUS", "")
    artifact_url = os.environ.get("ARTIFACT_URL", "")
    text = (
        f"### ASCII and diagnostics screenshot evidence: {job_status}\n"
        "Chromium: ASCII and diagnostics plus light/dark card flows, LTR/RTL axes and the minimal composition at 320/1280px, eighteen captures, shared PNG/hash/canonical/run validation.\n"
        "Geometry and intentional fault witnesses: axis-layout.json; composed examples: composition-layout.json.\n"
        "Firefox/WebKit and real mobile devices unmeasured; Chromium narrow viewport covered; no pixel regression baseline.\n"
        f"Failed/partial receipts do not count as success. Evidence (14 days): {artifact_url}\n"
    )
    _append_file("GITHUB_STEP_SUMMARY", text)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("verify-ghi", help="Verify vendored gh_identity.py loads under stdlib.")

    p_sync = subparsers.add_parser("sync-env", help="Sync locked uv environment and export .venv to GITHUB_PATH.")
    p_sync.add_argument("--group", action="append", default=[], help="Optional dependency group.")
    p_sync.add_argument("--no-dev", action="store_true", help="Exclude dev dependency group.")
    p_sync.add_argument("--playwright", action="store_true", help="Install Chromium playwright shell.")

    p_xp = subparsers.add_parser("fetch-xprobe", help="Fetch xprobe.py JUnit importer atomically.")
    p_xp.add_argument("--ref", default=os.environ.get("XPROBE_COMMIT", "main"))
    p_xp.add_argument("--dest", type=Path, default=Path("build/shared/xprobe.py"))

    subparsers.add_parser("verify-stdlib-import", help="Verify ascii_artist imports cleanly under -S.")

    p_pt = subparsers.add_parser("run-pytest", help="Create report dir and execute pytest JUnit suite.")
    p_pt.add_argument("--junitxml", type=Path, required=True)

    subparsers.add_parser("follow-main-check", help="Fetch xprobe and run pytest for follow-main verification.")
    subparsers.add_parser("build-pages", help="Sync brand icons, diagnostics, guide page, and demos into _site.")
    subparsers.add_parser("summarize-pages-evidence", help="Write screenshot evidence summary to GITHUB_STEP_SUMMARY.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "verify-ghi":
        return cmd_verify_ghi()
    if args.command == "sync-env":
        return cmd_sync_env(groups=args.group, no_dev=args.no_dev, playwright=args.playwright)
    if args.command == "fetch-xprobe":
        return cmd_fetch_xprobe(ref=args.ref, dest=args.dest)
    if args.command == "verify-stdlib-import":
        return cmd_verify_stdlib_import()
    if args.command == "run-pytest":
        return cmd_run_pytest(junitxml=args.junitxml)
    if args.command == "follow-main-check":
        return cmd_follow_main_check()
    if args.command == "build-pages":
        return cmd_build_pages()
    if args.command == "summarize-pages-evidence":
        return cmd_summarize_pages_evidence()
    return 1


if __name__ == "__main__":
    sys.exit(main())
