from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date, timedelta
from .. import models


def get_summary_metrics(db: Session) -> dict:
    total_events = db.query(models.Event).count()
    avg_severity = db.query(func.avg(models.Event.severity)).scalar() or 0.0
    return {
        "total_events": int(total_events),
        "avg_severity": float(avg_severity),
    }


def get_recent_trends(db: Session, days: int = 7) -> list[dict]:
    start = date.today() - timedelta(days=days)
    q = (
        db.query(models.Event.date, func.count(models.Event.id).label("count"))
        .filter(models.Event.date >= start)
        .group_by(models.Event.date)
        .order_by(models.Event.date)
    )
    return [{"date": r.date.isoformat(), "count": int(r.count)} for r in q]