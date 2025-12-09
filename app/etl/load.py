from sqlalchemy.orm import Session
import pandas as pd
from .. import models
from .transform import clean_dataframe, df_to_event_models
from ..utils.logging_utils import get_logger

logger = get_logger(__name__)


def upsert_events(df: pd.DataFrame, db: Session):
    df = clean_dataframe(df)
    events = df_to_event_models(df)

    for e in events:
        agency = (
            db.query(models.Agency)
            .filter_by(name=e.agency_name, region=e.region)
            .first()
        )
        if not agency:
            agency = models.Agency(name=e.agency_name, region=e.region)
            db.add(agency)
            db.flush()  # get ID

        event = models.Event(
            agency_id=agency.id,
            date=e.date,
            category=e.category,
            severity=e.severity,
            metric_value=e.metric_value,
        )
        db.add(event)

    db.commit()
    logger.info("Upserted %d events into database", len(events))