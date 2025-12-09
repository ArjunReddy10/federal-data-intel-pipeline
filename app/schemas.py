from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class EventIn(BaseModel):
    agency_name: str
    region: str
    date: date
    category: str
    severity: float = Field(ge=0)
    metric_value: float = Field(ge=0)


class EventSummary(BaseModel):
    total_events: int
    avg_severity: float


class TrendPoint(BaseModel):
    date: str
    count: int


class DailyReport(BaseModel):
    metrics: EventSummary
    summary: str
    # trends kept generic for now
    trends: list