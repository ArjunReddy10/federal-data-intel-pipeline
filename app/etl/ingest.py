import requests
import pandas as pd
from pathlib import Path
from ..utils.logging_utils import get_logger

logger = get_logger(__name__)


def fetch_api_data(url: str) -> pd.DataFrame:
    logger.info("Fetching data from API: %s", url)
    resp = requests.get(url, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    df = pd.json_normalize(data)
    logger.info("Fetched %d rows from API", len(df))
    return df


def load_csv(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    logger.info("Loading CSV from %s", path)
    df = pd.read_csv(path)
    logger.info("Loaded %d rows from CSV", len(df))
    return df