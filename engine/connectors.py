import sqlite3
from pathlib import Path


def connect_sqlite(db_path: str):
    return sqlite3.connect(db_path)


def get_sqlite_tables(conn):
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        AND name NOT LIKE 'sqlite_%'
        """
    )
    return [row[0] for row in cursor.fetchall()]


def get_sqlite_columns(conn, table_name: str):
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table_name})")
    rows = cursor.fetchall()

    return [
        {
            "column_name": row[1],
            "data_type": row[2],
            "not_null": bool(row[3]),
            "pk": bool(row[5]),
        }
        for row in rows
    ]