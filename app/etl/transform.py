import pandas as pd
from typing import List
from ..schemas import EventIn
from ..utils.logging_utils import get_logger

logger = get_logger(__name__)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    expected_cols = [
        "agency_name",
        "region",
        "date",
        "category",
        "severity",
        "metric_value",
    ]
    missing = [c for c in expected_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df.dropna(subset=["agency_name", "date", "category"])
    df["severity"] = df["severity"].fillna(0)
    df["metric_value"] = df["metric_value"].fillna(0)
    df["region"] = df["region"].fillna("UNKNOWN")
    logger.info("Cleaned dataframe with %d rows", len(df))
    return df


def df_to_event_models(df: pd.DataFrame) -> List[EventIn]:
    events: List[EventIn] = []
    for _, row in df.iterrows():
        events.append(
            EventIn(
                agency_name=str(row["agency_name"]),
                region=str(row["region"]),
                date=row["date"],
                category=str(row["category"]),
                severity=float(row["severity"]),
                metric_value=float(row["metric_value"]),
            )
        )
    logger.info("Converted dataframe to %d EventIn models", len(events))
    return events