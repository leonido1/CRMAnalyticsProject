from typing import List

from sqlalchemy import text

from src.warehouse.db import get_engine


def revenue_by_month() -> List[dict]:
    query = text(
        """
        SELECT
            DATE_TRUNC('month', order_date)::date AS month,
            COUNT(*) AS order_count,
            SUM(amount) AS total_revenue
        FROM fact_orders
        WHERE status = 'completed'
        GROUP BY 1
        ORDER BY 1
        """
    )
    engine = get_engine()
    with engine.connect() as connection:
        rows = connection.execute(query).mappings().all()
    return [dict(row) for row in rows]


def top_customers(limit: int = 5) -> List[dict]:
    query = text(
        """
        SELECT
            c.customer_id,
            c.first_name,
            c.last_name,
            SUM(o.amount) AS lifetime_value
        FROM dim_customers c
        JOIN fact_orders o ON c.customer_id = o.customer_id
        WHERE o.status = 'completed'
        GROUP BY c.customer_id, c.first_name, c.last_name
        ORDER BY lifetime_value DESC
        LIMIT :limit
        """
    )
    engine = get_engine()
    with engine.connect() as connection:
        rows = connection.execute(query, {"limit": limit}).mappings().all()
    return [dict(row) for row in rows]


def channel_performance() -> List[dict]:
    query = text(
        """
        SELECT
            channel,
            COUNT(*) AS total_events,
            SUM(CASE WHEN event_type = 'deal_won' THEN 1 ELSE 0 END) AS won_events
        FROM fact_crm_events
        GROUP BY channel
        ORDER BY total_events DESC
        """
    )
    engine = get_engine()
    with engine.connect() as connection:
        rows = connection.execute(query).mappings().all()
    return [dict(row) for row in rows]
