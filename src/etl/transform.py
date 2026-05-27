from typing import Dict

import pandas as pd


def _validate_columns(df: pd.DataFrame, required: set[str], name: str) -> None:
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns in {name}: {sorted(missing)}")


def _transform_customers(customers_df: pd.DataFrame) -> pd.DataFrame:
    required = {"customer_id", "first_name", "last_name", "email", "signup_date", "country"}
    _validate_columns(customers_df, required, "customers")

    frame = customers_df.copy()
    frame = frame.dropna(subset=["customer_id", "email"])
    frame["customer_id"] = frame["customer_id"].astype(int)
    frame["email"] = frame["email"].astype(str).str.lower().str.strip()
    frame["first_name"] = frame["first_name"].astype(str).str.strip()
    frame["last_name"] = frame["last_name"].astype(str).str.strip()
    frame["country"] = frame["country"].astype(str).str.upper().str.strip()
    frame["signup_date"] = pd.to_datetime(frame["signup_date"], errors="coerce").dt.date
    frame = frame.dropna(subset=["signup_date"])
    frame = frame.drop_duplicates(subset=["customer_id"])
    return frame


def _transform_orders(orders_df: pd.DataFrame) -> pd.DataFrame:
    required = {"order_id", "customer_id", "order_date", "amount", "currency", "status"}
    _validate_columns(orders_df, required, "orders")

    frame = orders_df.copy()
    frame = frame.dropna(subset=["order_id", "customer_id", "amount"])
    frame["order_id"] = frame["order_id"].astype(int)
    frame["customer_id"] = frame["customer_id"].astype(int)
    frame["order_date"] = pd.to_datetime(frame["order_date"], errors="coerce").dt.date
    frame["amount"] = pd.to_numeric(frame["amount"], errors="coerce")
    frame["currency"] = frame["currency"].astype(str).str.upper().str.strip()
    frame["status"] = frame["status"].astype(str).str.lower().str.strip()
    frame = frame.dropna(subset=["order_date", "amount"])
    frame = frame[frame["amount"] >= 0]
    frame = frame.drop_duplicates(subset=["order_id"])
    return frame


def _transform_events(events_df: pd.DataFrame) -> pd.DataFrame:
    required = {"event_id", "customer_id", "event_type", "channel", "event_time"}
    _validate_columns(events_df, required, "events")

    frame = events_df.copy()
    frame = frame.dropna(subset=["event_id", "customer_id", "event_time"])
    frame["event_id"] = frame["event_id"].astype(str).str.strip()
    frame["customer_id"] = frame["customer_id"].astype(int)
    frame["event_type"] = frame["event_type"].astype(str).str.lower().str.strip()
    frame["channel"] = frame["channel"].astype(str).str.lower().str.strip()
    frame["event_time"] = pd.to_datetime(frame["event_time"], errors="coerce")
    frame = frame.dropna(subset=["event_time"])
    frame = frame.drop_duplicates(subset=["event_id"])
    return frame


def clean_and_validate(datasets: Dict[str, pd.DataFrame]) -> Dict[str, pd.DataFrame]:
    customers = _transform_customers(datasets["customers"])
    orders = _transform_orders(datasets["orders"])
    events = _transform_events(datasets["events"])

    valid_customer_ids = set(customers["customer_id"].tolist())
    orders = orders[orders["customer_id"].isin(valid_customer_ids)].reset_index(drop=True)
    events = events[events["customer_id"].isin(valid_customer_ids)].reset_index(drop=True)

    return {
        "customers": customers.reset_index(drop=True),
        "orders": orders,
        "events": events,
    }
