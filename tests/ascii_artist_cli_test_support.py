"""Test-only loader for the canonical, SHA-locked cli_args runner.

All subprocess argument assembly and execution belongs to cli_args.run_cli.
Never import a shared top-level 'vendor' package in combined Aoi test runs.
"""
import importlib.util
import sys
from pathlib import Path

KEY = "ascii_artist_cli_args"
if KEY not in sys.modules:
    src = Path(__file__).resolve().parents[1] / "vendor" / "cli_args.py"
    spec = importlib.util.spec_from_file_location(KEY, src)
    module = importlib.util.module_from_spec(spec)
    sys.modules[KEY] = module
    spec.loader.exec_module(module)

run_cli = sys.modules[KEY].run_cli
