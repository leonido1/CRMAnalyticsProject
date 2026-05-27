import json
from pathlib import Path
from typing import Any, Dict

import pandas as pd

from src.config import CUSTOMERS_CSV_PATH, FAKE_API_DATA_PATH, ORDERS_CSV_PATH


def extract_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"CSV data source not found: {path}")
    return pd.read_csv(path)


def extract_fake_api_json(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Fake API JSON source not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        payload: Any = json.load(file)

    if not isinstance(payload, list):
        raise ValueError("Fake API payload must be a JSON array.")

    return pd.DataFrame(payload)

#####
def extract_all_sources() -> Dict[str, pd.DataFrame]:
    customers_df = extract_csv(CUSTOMERS_CSV_PATH)
    orders_df = extract_csv(ORDERS_CSV_PATH)
    events_df = extract_fake_api_json(FAKE_API_DATA_PATH)

    return {
        "customers": customers_df,
        "orders": orders_df,
        "events": events_df,
    }
