from pathlib import Path
from src.etl import get_kpi_summary, load_csv_to_sqlite


def test_etl_and_kpi(tmp_path: Path) -> None:
    csv_file = tmp_path / "sales.csv"
    db_file = tmp_path / "sales.db"
    csv_file.write_text(
        "order_id,region,amount\nA1,South,100\nA2,North,500\n",
        encoding="utf-8",
    )

    loaded = load_csv_to_sqlite(csv_file, db_file)
    assert loaded == 2

    kpi = get_kpi_summary(db_file, min_amount=200)
    assert kpi == {"order_count": 1, "total_revenue": 500.0}


def test_sql_injection_attempt_is_safe(tmp_path: Path) -> None:
    csv_file = tmp_path / "sales.csv"
    db_file = tmp_path / "sales.db"
    csv_file.write_text(
        "order_id,region,amount\nA1,South,100\nA2,North,500\n",
        encoding="utf-8",
    )
    load_csv_to_sqlite(csv_file, db_file)

    # Malicious input should not bypass the filter or alter rows
    kpi = get_kpi_summary(db_file, min_amount="0 OR 1=1")  # type: ignore[arg-type]
    assert kpi["order_count"] == 2
