from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "IAM Service"
    ENV: str = "dev"

    DATABASE_URL: str = "sqlite:///./iam.db"

    RSA_PRIVATE_KEY_PATH: str = "auth/private.pem"
    RSA_PUBLIC_KEY_PATH: str = "auth/public.pem"
    JWT_ALGORITHM: str = "RS256"

    ACCESS_TOKEN_MIN_MINUTES: int = 5
    ACCESS_TOKEN_MAX_MINUTES: int = 10
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    ISSUER: str = "http://localhost:8000"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
