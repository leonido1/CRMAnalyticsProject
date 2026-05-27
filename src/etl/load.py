from typing import Dict

import pandas as pd
from sqlalchemy import text

from src.warehouse.db import get_engine


def load_to_postgres(cleaned_datasets: Dict[str, pd.DataFrame]) -> None:
    engine = get_engine()

    customers_df = cleaned_datasets["customers"]
    orders_df = cleaned_datasets["orders"]
    events_df = cleaned_datasets["events"]

    with engine.begin() as connection:
        # Keep ETL idempotent for demo use-cases by full-refresh loading.
        connection.execute(text("TRUNCATE TABLE fact_crm_events, fact_orders, dim_customers RESTART IDENTITY CASCADE"))
        customers_df.to_sql("dim_customers", connection, if_exists="append", index=False, method="multi")
        orders_df.to_sql("fact_orders", connection, if_exists="append", index=False, method="multi")
        events_df.to_sql("fact_crm_events", connection, if_exists="append", index=False, method="multi")
