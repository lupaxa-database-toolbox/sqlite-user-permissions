"""Open a SQLite database file and report role support honestly."""

from __future__ import annotations

import sqlite3
from sqlite3 import Connection, Cursor

SQLITE_NO_ROLES_MESSAGE = "SQLite does not support user roles or privileges."


def format_table(headers: list[str], rows: list[list[str]]) -> str:
    """Render headers and rows as a fixed-width ASCII table."""
    if not headers:
        return ""
    widths = [len(header) for header in headers]
    normalised: list[list[str]] = []
    for row in rows:
        cells = [str(cell) if cell is not None else "" for cell in row]
        normalised.append(cells)
        for index, cell in enumerate(cells):
            widths[index] = max(widths[index], len(cell))
    border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"

    def render_row(cells: list[str]) -> str:
        padded = [cells[index].ljust(widths[index]) for index in range(len(headers))]
        return "| " + " | ".join(padded) + " |"

    lines = [border, render_row(headers), border]
    lines.extend(render_row(row) for row in normalised)
    lines.append(border)
    return "\n".join(lines)


class SQLiteUserPermissionsFetcher:
    """Connect to SQLite and report that roles and privileges are unsupported."""

    def __init__(self, *, database: str, output: str | None = None) -> None:
        self.database = database
        self.output = output
        self.dbh: Connection | None = None
        self.cursor: Cursor | None = None

    def connect_to_database(self) -> None:
        """Open the SQLite database file."""
        try:
            self.dbh = sqlite3.connect(self.database)
            self.cursor = self.dbh.cursor()
        except sqlite3.Error as err:
            raise ConnectionError(str(err)) from err

    def fetch_users_and_permissions(self) -> str:
        """Return a table explaining SQLite has no user roles or privileges."""
        return format_table(["Message"], [[SQLITE_NO_ROLES_MESSAGE]])

    def display_users_and_permissions(self) -> str:
        """Connect, then print or write the honesty message."""
        self.connect_to_database()
        table = self.fetch_users_and_permissions()
        if self.output:
            with open(self.output, "w", encoding="utf-8") as outfile:
                outfile.write(table + "\n")
        else:
            print(table)
        return table

    def close_connection(self) -> None:
        """Close the cursor and connection."""
        if self.cursor is not None:
            self.cursor.close()
            self.cursor = None
        if self.dbh is not None:
            self.dbh.close()
            self.dbh = None
