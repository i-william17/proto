import requests
from app.core.config import get_settings

settings = get_settings()

JWKS_CACHE = None


def load_jwks():
    global JWKS_CACHE

    if JWKS_CACHE is None:
        print("🔄 Loading JWKS from IAM:", settings.IAM_JWKS_URL)
        resp = requests.get(settings.IAM_JWKS_URL)
        resp.raise_for_status()
        JWKS_CACHE = resp.json()
        print("✅ JWKS loaded and cached")

    return JWKS_CACHE
