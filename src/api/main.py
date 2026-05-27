from fastapi import FastAPI, Query

from src.analytics.metrics import channel_performance, revenue_by_month, top_customers
from src.models.schemas import ChannelPerformance, RevenueByMonth, TopCustomer

app = FastAPI(title="CRM Analytics API", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/metrics/revenue-by-month", response_model=list[RevenueByMonth])
def get_revenue_by_month() -> list[RevenueByMonth]:
    return [RevenueByMonth(**row) for row in revenue_by_month()]


@app.get("/metrics/top-customers", response_model=list[TopCustomer])
def get_top_customers(limit: int = Query(default=5, ge=1, le=100)) -> list[TopCustomer]:
    return [TopCustomer(**row) for row in top_customers(limit=limit)]


@app.get("/metrics/channel-performance", response_model=list[ChannelPerformance])
def get_channel_performance() -> list[ChannelPerformance]:
    return [ChannelPerformance(**row) for row in channel_performance()]
