"""Test-only loader for SHA-locked vendor files, isolated by repository name."""
import importlib.util
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("ascii_artist_cli_args", ROOT / "vendor/cli_args.py")
_cli_args = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _cli_args
_spec.loader.exec_module(_cli_args)


def load_vendored(name, relpath):
    """Resolve the repository-relative path through the canonical loader."""
    return _cli_args.load_vendored(name, ROOT / relpath)


run_cli = load_vendored("ascii_artist_cli_args", "vendor/cli_args.py").run_cli
