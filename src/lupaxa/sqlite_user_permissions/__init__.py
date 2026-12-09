"""Report honestly that SQLite has no user roles or privileges.

The PyPI distribution name is ``lupaxa-sqlite-user-permissions``. Import this
package as ``lupaxa.sqlite_user_permissions``.
"""

from __future__ import annotations

from lupaxa.sqlite_user_permissions.core import SQLITE_NO_ROLES_MESSAGE, SQLiteUserPermissionsFetcher, format_table
from lupaxa.sqlite_user_permissions.version import __version__, get_version

__all__ = [
    "SQLITE_NO_ROLES_MESSAGE",
    "SQLiteUserPermissionsFetcher",
    "__version__",
    "format_table",
    "get_version",
]
