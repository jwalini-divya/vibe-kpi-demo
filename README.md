# vibe-kpi-demo

Simple Python ETL and KPI summary workflow built with CSV, SQLite, and `pytest`.

## Structure
- `data/sample_sales.csv` — sample sales dataset
- `src/etl.py` — loads CSV into SQLite and runs parameterized KPI queries
- `tests/test_etl.py` — automated `pytest` verification
- `.gitignore` — blocks local databases, caches, and secrets

## Run Tests
```bash
python -m pip install pytest
python -m pytest -q
