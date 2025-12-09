import pandas as pd
from app.etl.transform import clean_dataframe
from app.etl.transform import df_to_event_models


def test_clean_and_convert():
    df = pd.DataFrame(
        [
            {
                "agency_name": "Agency A",
                "region": "East",
                "date": "2025-01-01",
                "category": "type1",
                "severity": 2,
                "metric_value": 10,
            }
        ]
    )
    cleaned = clean_dataframe(df)
    events = df_to_event_models(cleaned)
    assert len(events) == 1
    assert events[0].agency_name == "Agency A"