from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Accounting Service"

    # IAM base URL & JWKS URL
    IAM_URL: str = "http://localhost:8000"
    IAM_JWKS_URL: str | None = None

    # JWT verification
    ISSUER: str = "http://localhost:8000"
    ALGORITHM: str = "RS256"

    class Config:
        env_file = ".env"

    def __init__(self, **data):
        super().__init__(**data)
        if self.IAM_JWKS_URL is None:
            self.IAM_JWKS_URL = f"{self.IAM_URL}/.well-known/jwks.json"


@lru_cache()
def get_settings():
    return Settings()
