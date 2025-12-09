from fastapi import Depends
from sqlalchemy.orm import Session

from .database import get_db
from .auth.api_key import get_api_key


def get_secured_db(
    db: Session = Depends(get_db),
    _: str = Depends(get_api_key),  # forces API key check
) -> Session:
    return db