from fastapi import FastAPI, Depends, UploadFile, File
from sqlalchemy.orm import Session
from io import BytesIO
import pandas as pd

from .database import Base, engine
from .deps import get_secured_db
from .etl.ingest import fetch_api_data
from .etl.load import upsert_events
from .etl.analytics import get_summary_metrics, get_recent_trends
from .etl.reports import generate_daily_report
from .utils.logging_utils import get_logger

logger = get_logger(__name__)

# Create tables at startup (for dev; in prod you'd use migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Federal Data Intelligence Pipeline",
    version="1.0.0",
    openapi_extra={
        "components": {
            "securitySchemes": {
                "ApiKeyAuth": {
                    "type": "apiKey",
                    "in": "header",
                    "name": "x-api-key",
                }
            }
        },
        # Apply ApiKeyAuth globally so Swagger shows the Authorize button
        "security": [{"ApiKeyAuth": []}],
    },
)


@app.post("/ingest/from-api", tags=["ingest"])
def ingest_from_api(
    url: str,
    db: Session = Depends(get_secured_db),
):
    """
    Fetch JSON data from a remote API, normalize to tabular form,
    and upsert into the database.
    """
    df = fetch_api_data(url)
    upsert_events(df, db)
    return {"status": "ok", "rows": len(df)}


@app.post("/ingest/from-file", tags=["ingest"])
async def ingest_from_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_secured_db),
):
    """
    Upload a CSV file with columns:
    agency_name, region, date, category, severity, metric_value
    and ingest it into the database.
    """
    contents = await file.read()
    df = pd.read_csv(BytesIO(contents))
    upsert_events(df, db)
    return {"status": "ok", "rows": len(df)}


@app.get("/analytics/summary", tags=["analytics"])
def analytics_summary(
    db: Session = Depends(get_secured_db),
):
    """
    Get global summary metrics such as total_events and avg_severity.
    """
    return get_summary_metrics(db)


@app.get("/analytics/trends", tags=["analytics"])
def analytics_trends(
    days: int = 7,
    db: Session = Depends(get_secured_db),
):
    """
    Get event volume trends for the last N days.
    """
    return get_recent_trends(db, days)


@app.get("/reports/daily", tags=["reports"])
def daily_report(
    db: Session = Depends(get_secured_db),
):
    """
    Generate a daily executive-style report (optionally AI-powered)
    based on current metrics and recent trends.
    """
    return generate_daily_report(db)