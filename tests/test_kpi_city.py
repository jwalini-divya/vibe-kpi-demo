from pathlib import Path
import pytest
from src.etl_load_sqlite import load_customers_to_sqlite
from src.kpi_city import city_kpi


def test_city_kpi_happy_path(tmp_path: Path) -> None:
    db_file = tmp_path / "analytics.db"
    load_customers_to_sqlite(Path("data/raw/customers_raw.csv"), db_file)
    result = city_kpi("Mumbai", db_file)
    assert result["customers"] == 3
    assert result["avg_spend"] > 0


def test_city_kpi_injection_attempt_rejected(tmp_path: Path) -> None:
    db_file = tmp_path / "analytics.db"
    load_customers_to_sqlite(Path("data/raw/customers_raw.csv"), db_file)
    with pytest.raises(ValueError, match="Unsupported city"):
        city_kpi("Mumbai' OR 1=1 --", db_file)
