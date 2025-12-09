from fastapi import HTTPException, Security, status
from fastapi.security.api_key import APIKeyHeader
from ..config import settings

# This tells FastAPI/Swagger that we use an API key in the header
api_key_header = APIKeyHeader(name="x-api-key", auto_error=False)


def get_api_key(api_key: str = Security(api_key_header)) -> str:
    """
    Dependency that validates the API key from the x-api-key header.
    Using Security(...) here is what makes the Authorize button appear.
    """
    if api_key == settings.API_KEY:
        return api_key

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing API key",
    )