from pathlib import Path

from sqlalchemy import text

from src.config import SCHEMA_SQL_PATH
from src.warehouse.db import get_engine


def read_schema_sql(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Schema file not found: {path}")
    return path.read_text(encoding="utf-8")


def initialize_database() -> None:
    schema_sql = read_schema_sql(SCHEMA_SQL_PATH)
    statements = [stmt.strip() for stmt in schema_sql.split(";") if stmt.strip()]

    engine = get_engine()
    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))


if __name__ == "__main__":
    initialize_database()
    print("Database schema initialized successfully.")
