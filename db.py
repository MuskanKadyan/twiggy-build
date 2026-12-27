# Small SQLite database: users, carts, confirmations, orders
import sqlite3
import config

def run(sql, args=()):
    """Run one query, save it, return (rows, number of rows changed)."""
    con = sqlite3.connect(config.DB_FILE, timeout=10)
    con.row_factory = sqlite3.Row
    try:
        with con:
            cur = con.execute(sql, args)
            return [dict(r) for r in cur.fetchall()], cur.rowcount
    finally:
        con.close()

for table in [
    "users(id TEXT PRIMARY KEY, email TEXT UNIQUE, password TEXT, salt TEXT, token TEXT, profile TEXT)",
    "carts(user_id TEXT PRIMARY KEY, items TEXT)",
    "confirmations(id TEXT PRIMARY KEY, user_id TEXT, snapshot TEXT, expires REAL)",
    "orders(id TEXT PRIMARY KEY, user_id TEXT, total INT, items TEXT, placed REAL, cancelled INT)",
]:
    run(f"CREATE TABLE IF NOT EXISTS {table}")
