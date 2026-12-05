"""Repository-relative CLI helpers for tests; loader ownership is shared."""
from scripts.ascii_artist_support import ROOT, cli_args


def load_vendored(name, relpath):
    """Resolve repository-relative test fixtures with the canonical loader."""
    return cli_args.load_vendored(name, ROOT / relpath)


run_cli = cli_args.run_cli
