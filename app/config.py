from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Federal Data Intelligence Pipeline"

    DB_URL: str = (
        "postgresql+psycopg2://postgres:postgres@db:5432/federal_data"
    )

    API_KEY: str = "supersecretapikey"
    OPENAI_API_KEY: str = ""

    class Config:
        env_file = ".env"


settings = Settings()