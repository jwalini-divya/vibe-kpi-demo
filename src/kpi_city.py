from pathlib import Path
import sqlite3

DB_PATH = Path("data/db/analytics.db")
ALLOWED_CITIES = {"Mumbai", "Hyderabad", "Bengaluru", "Delhi"}


def city_kpi(city: str, db_path: Path = DB_PATH) -> dict:
    if city not in ALLOWED_CITIES:
        raise ValueError(f"Unsupported city: {city}")
    with sqlite3.connect(db_path) as conn:
        row = conn.execute(
            """
            SELECT COUNT(*), AVG(monthly_spend), AVG(churned)
            FROM customers_raw
            WHERE city = ?
            """,
            (city,),
        ).fetchone()
    count, avg_spend, churn_rate = row
    return {
        "city": city,
        "customers": count,
        "avg_spend": round(avg_spend, 2) if avg_spend is not None else 0.0,
        "churn_rate": round(churn_rate, 2) if churn_rate is not None else 0.0,
    }


if __name__ == "__main__":
    print(city_kpi("Mumbai"))
