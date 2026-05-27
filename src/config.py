import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH if ENV_PATH.exists() else None)


def _env(name: str, default: str) -> str:
    value = os.getenv(name, default)
    return value.strip() if isinstance(value, str) else default


POSTGRES_HOST = _env("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(_env("POSTGRES_PORT", "5432"))
POSTGRES_DB = _env("POSTGRES_DB", "crm_warehouse")
POSTGRES_USER = _env("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = _env("POSTGRES_PASSWORD", "postgres")

DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

DATA_SOURCES_DIR = BASE_DIR / "data" / "sources"
CUSTOMERS_CSV_PATH = DATA_SOURCES_DIR / "customers.csv"
ORDERS_CSV_PATH = DATA_SOURCES_DIR / "orders.csv"
FAKE_API_DATA_PATH = Path(_env("FAKE_API_DATA_PATH", str(DATA_SOURCES_DIR / "fake_api_data.json")))

SQL_DIR = BASE_DIR / "sql"
SCHEMA_SQL_PATH = SQL_DIR / "schema.sql"
