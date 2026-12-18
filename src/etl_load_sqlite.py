from pathlib import Path
import sqlite3
import pandas as pd

RAW_CSV = Path("data/raw/customers_raw.csv")
DB_PATH = Path("data/db/analytics.db")


def load_customers_to_sqlite(csv_path: Path = RAW_CSV, db_path: Path = DB_PATH) -> int:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(csv_path)
    with sqlite3.connect(db_path) as conn:
        df.to_sql("customers_raw", conn, if_exists="replace", index=False)
    return len(df)


if __name__ == "__main__":
    count = load_customers_to_sqlite()
    print(f"Loaded {count} rows into {DB_PATH}")
