import csv
import sqlite3
from pathlib import Path


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS sales (
            order_id TEXT PRIMARY KEY,
            region TEXT NOT NULL,
            amount REAL NOT NULL
        )
        """
    )
    conn.commit()


def load_csv_to_sqlite(csv_path: Path, db_path: Path) -> int:
    with sqlite3.connect(db_path) as conn:
        init_db(conn)
        with csv_path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [
                (r["order_id"].strip(), r["region"].strip(), float(r["amount"]))
                for r in reader
            ]
        conn.executemany(
            "INSERT OR REPLACE INTO sales (order_id, region, amount) VALUES (?, ?, ?)",
            rows,
        )
        conn.commit()
    return len(rows)


def get_kpi_summary(db_path: Path, min_amount: float = 0.0) -> dict[str, float | int]:
    with sqlite3.connect(db_path) as conn:
        order_count, total_revenue = conn.execute(
            "SELECT COUNT(*), COALESCE(SUM(amount), 0) FROM sales WHERE amount >= ?",
            (min_amount,),
        ).fetchone()
    return {"order_count": int(order_count), "total_revenue": float(total_revenue)}
