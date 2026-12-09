"""Command-line interface for SQLite user permissions."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from lupaxa.sqlite_user_permissions.core import SQLiteUserPermissionsFetcher


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Report SQLite role and privilege support for a database file.")
    parser.add_argument("--database", required=True, help="Path to the SQLite database file")
    parser.add_argument("--output", help="Output filename (optional, if not provided will print to screen)")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    args = _parser().parse_args(list(argv) if argv is not None else None)
    fetcher = SQLiteUserPermissionsFetcher(database=args.database, output=args.output)
    try:
        fetcher.display_users_and_permissions()
    except (ConnectionError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 1
    finally:
        fetcher.close_connection()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
