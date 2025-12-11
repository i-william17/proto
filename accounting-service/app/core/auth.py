import json
import base64
import requests

from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError

from app.core.config import get_settings

settings = get_settings()

security = HTTPBearer()

# Cached PEM public key for local verification
_PUBLIC_KEY = None


# ---------------------------------------------------------
# FETCH PUBLIC KEY FROM IAM (JWKS)
# ---------------------------------------------------------
def fetch_public_key():
    """
    Loads the RSA public key from IAM using its JWKS endpoint.
    Converts JWK → RSA Public Key → PEM format.
    """
    global _PUBLIC_KEY

    print(f"🔄 Fetching JWKS from {settings.IAM_JWKS_URL} ...")

    jwks = requests.get(settings.IAM_JWKS_URL).json()
    jwk = jwks["keys"][0]

    # Extract modulus & exponent from JWK
    n = int.from_bytes(base64.urlsafe_b64decode(jwk["n"] + "=="), "big")
    e = int.from_bytes(base64.urlsafe_b64decode(jwk["e"] + "=="), "big")

    # Convert JWK → RSA Public Key → PEM
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.hazmat.primitives import serialization

    rsa_key = rsa.RSAPublicNumbers(e, n).public_key()

    _PUBLIC_KEY = rsa_key.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo
    )

    print("✅ Public key loaded & cached from IAM")


def get_public_key():
    """Returns PEM public key, loading it if needed."""
    if _PUBLIC_KEY is None:
        fetch_public_key()
    return _PUBLIC_KEY


# ---------------------------------------------------------
# VERIFY TOKEN LOCALLY (Preferred)
# ---------------------------------------------------------
def verify_access_token(token: str):
    """
    ⚡ FAST + OFFLINE verification of access token.
    Uses cached public key from IAM.

    This is the main authentication method for microservices.
    """
    try:
        payload = jwt.decode(
            token,
            get_public_key(),
            algorithms=[settings.ALGORITHM],
            issuer=settings.ISSUER
        )
        return payload

    except JWTError as e:
        print("❌ Local token verification failed:", e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token"
        )


# ---------------------------------------------------------
# REMOTE VERIFICATION WITH IAM (Optional)
# ---------------------------------------------------------
def verify_with_iam(token: str):
    """
    Optional fallback for remote verification.
    Slow, but guaranteed correct if local verification fails.
    """
    print("🌐 Verifying token remotely with IAM...")

    try:
        res = requests.post(
            f"{settings.IAM_URL}/auth/verify",
            json={"token": token},
            timeout=3
        )

        if res.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token invalid (IAM verification failed)"
            )

        return res.json()

    except Exception as e:
        print("❌ IAM verification failed:", e)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unable to verify token with IAM"
        )


# ---------------------------------------------------------
# FASTAPI DEPENDENCIES
# ---------------------------------------------------------
def auth_dependency(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    DEFAULT:
    ✔ Uses local public key to verify token.
    ✔ IAM is never contacted during normal authentication.
    ✔ Microservice remains stateless.
    """
    token = credentials.credentials
    return verify_access_token(token)


def iam_auth_dependency(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    OPTIONAL:
    Uses IAM’s /auth/verify endpoint instead of local verify.
    """
    token = credentials.credentials
    return verify_with_iam(token)
