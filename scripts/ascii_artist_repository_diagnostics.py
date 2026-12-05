"""Build canonical repository diagnostics JSON/JSONL/HTML for Pages."""
from __future__ import annotations

import argparse, json, os, platform, sys
from pathlib import Path; from typing import Any, Mapping

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "myon-bioinformatics/ascii_artist"
JSON_NAME = "repository-diagnostics.json"
JSONL_NAME = "repository-diagnostics.jsonl"
HTML_NAME = "repository-diagnostics.html"


if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.ascii_artist_support import cli_args

RESOLVER = cli_args.load_vendored("ascii_artist_vendor_github_public_resolver", ROOT / "vendor/github_public_resolver.py")
GH_IDENTITY = cli_args.load_vendored("ascii_artist_vendor_gh_identity", ROOT / "vendor/gh_identity.py")


def _tracked_bytes() -> int:
    observation = GH_IDENTITY.git_ls_files(ROOT)
    if observation["truncated"]:
        raise RuntimeError("tracked-file inventory was truncated")
    total = 0
    for item in observation["paths"]:
        path = ROOT / item
        if path.is_file():
            total += path.stat().st_size
    return total


def build_record(
    env: Mapping[str, str] | None = None,
    *,
    generated_at: str | None = None,
) -> dict[str, Any]:
    env = os.environ if env is None else env
    record = GH_IDENTITY.repository_metadata_v1(
        ROOT,
        repository=REPOSITORY,
        env=env,
        measurements={"working_tree_bytes": _tracked_bytes()},
        tooling={"python": platform.python_version()},
    )
    if generated_at is not None:
        record["generated_at"] = generated_at
        GH_IDENTITY.validate_repository_metadata_v1(record)
    return record


build_payload = RESOLVER.diagnostics_payload


def page_html() -> str:
    """The shared diagnostics page from PySaiyanWeBoo (bundled CSS and renderer embedded, nothing from a CDN)."""
    import pysaiyanweboo  # the pinned git dependency in the dev group

    return pysaiyanweboo.repository_diagnostics_page(REPOSITORY)


def write_outputs(out_dir: Path, *, probe: bool = True) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    record = build_record()
    payload = build_payload(record, probe=probe)
    (out_dir / JSON_NAME).write_text(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    GH_IDENTITY.validate_repository_metadata_v1(record)
    (out_dir / JSONL_NAME).write_text(
        json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    (out_dir / HTML_NAME).write_text(page_html(), encoding="utf-8")
    return payload


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("target", nargs="?", type=Path, default=ROOT / "_site", help="site directory to write into (default: _site)")
    write_outputs(parser.parse_args(argv).target)


if __name__ == "__main__":
    raise SystemExit(main())
