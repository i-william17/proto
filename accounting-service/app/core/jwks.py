import requests
from app.core.config import get_settings

settings = get_settings()


class JWKSCache:
    def __init__(self):
        self.jwks: dict | None = None

    def load(self):
        print(f"🔄 Fetching JWKS from {settings.IAM_JWKS_URL} ...")
        resp = requests.get(settings.IAM_JWKS_URL, timeout=5)
        resp.raise_for_status()
        self.jwks = resp.json()
        print("✅ JWKS loaded")

    def get_key(self, kid: str) -> dict | None:
        if not self.jwks:
            self.load()

        for key in self.jwks["keys"]:
            if key.get("kid") == kid:
                return key

        # Maybe IAM restarted → refresh JWKS
        print("⚠️ Signing key not found, refreshing JWKS...")
        self.load()
        for key in self.jwks["keys"]:
            if key.get("kid") == kid:
                return key

        return None


jwks_cache = JWKSCache()
