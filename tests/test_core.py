"""SQLite behaviour with a temporary database file."""

from __future__ import annotations

import sqlite3

from lupaxa.sqlite_user_permissions.core import SQLITE_NO_ROLES_MESSAGE, SQLiteUserPermissionsFetcher, format_table


def test_format_table_message_row() -> None:
    table = format_table(["Message"], [[SQLITE_NO_ROLES_MESSAGE]])
    assert "Message" in table
    assert SQLITE_NO_ROLES_MESSAGE in table


def test_display_reports_no_roles_after_connect(tmp_path) -> None:
    database = tmp_path / "sample.db"
    sqlite3.connect(database).close()
    outfile = tmp_path / "out.txt"
    fetcher = SQLiteUserPermissionsFetcher(database=str(database), output=str(outfile))
    fetcher.display_users_and_permissions()
    text = outfile.read_text(encoding="utf-8")
    assert SQLITE_NO_ROLES_MESSAGE in text
    fetcher.close_connection()


def test_fetch_message_without_live_roles(tmp_path) -> None:
    database = tmp_path / "other.db"
    with sqlite3.connect(database) as connection:
        connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY)")
    fetcher = SQLiteUserPermissionsFetcher(database=str(database))
    fetcher.connect_to_database()
    table = fetcher.fetch_users_and_permissions()
    assert SQLITE_NO_ROLES_MESSAGE in table
    fetcher.close_connection()
