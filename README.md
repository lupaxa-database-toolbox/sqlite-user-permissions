<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">SQLite User Permissions</h1>

SQLite User Permissions opens a SQLite database file and reports that SQLite has no user accounts, roles, or privileges. The file is opened so a missing or unreadable path fails immediately. There is no privilege catalogue to query.

The PyPI name is `lupaxa-sqlite-user-permissions`. The import path is `lupaxa.sqlite_user_permissions`. The console script is `sqlite-user-permissions`.

## Install

```bash
pip install lupaxa-sqlite-user-permissions
```

Requires Python 3.11 or newer. SQLite comes with Python.

## Examples

Check a database file:

```bash
sqlite-user-permissions --database ./shop.sqlite
```

Write the same message to a file:

```bash
sqlite-user-permissions --database ./shop.sqlite --output users.txt
```

The report is always this table:

```text
+----------------------------------------------------+
| Message                                            |
+----------------------------------------------------+
| SQLite does not support user roles or privileges.  |
+----------------------------------------------------+
```

A path that does not exist, or a file that is not a database SQLite can open, is reported as an error. File-system permissions on the database file are outside this tool.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
