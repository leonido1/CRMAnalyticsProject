from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel


class RevenueByMonth(BaseModel):
    month: date
    order_count: int
    total_revenue: Decimal


class TopCustomer(BaseModel):
    customer_id: int
    first_name: str
    last_name: str
    lifetime_value: Decimal


class ChannelPerformance(BaseModel):
    channel: str
    total_events: int
    won_events: int
