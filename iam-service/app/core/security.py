import os
import json
import base64
import random
from pathlib import Path
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any, Literal
from uuid import uuid4

from passlib.context import CryptContext
from jose import jwt, JWTError
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

from app.core.config import get_settings

settings = get_settings()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

PRIVATE_KEY_PATH = Path(settings.RSA_PRIVATE_KEY_PATH)
PUBLIC_KEY_PATH = Path(settings.RSA_PUBLIC_KEY_PATH)
ALGORITHM = settings.JWT_ALGORITHM

TokenType = Literal["access", "refresh"]


# ------------------------------------------------------------
# CREATE RSA KEYPAIR ON IAM STARTUP
# ------------------------------------------------------------
def generate_rsa_keypair():
    if PRIVATE_KEY_PATH.exists() and PUBLIC_KEY_PATH.exists():
        print("🔐 Existing RSA keys found. Using existing keys.")
        return

    print("🔐 Generating new RSA keypair...")

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )

    private_pem = private_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    )
    PRIVATE_KEY_PATH.write_bytes(private_pem)

    public_key = private_key.public_key()
    public_pem = public_key.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    PUBLIC_KEY_PATH.write_bytes(public_pem)

    print("✅ RSA keypair generated — old tokens invalidated")


# ------------------------------------------------------------
# LOAD RSA KEYS
# ------------------------------------------------------------
def load_private_key():
    return PRIVATE_KEY_PATH.read_text()


def load_public_key():
    return PUBLIC_KEY_PATH.read_text()


# ------------------------------------------------------------
# PASSWORD HELPERS
# ------------------------------------------------------------
def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


# ------------------------------------------------------------
# CREATE ACCESS TOKEN (STAGGER EXPIRY 15–20 MIN)
# ------------------------------------------------------------
def create_access_token(user_id: int, scopes: list[str]) -> str:
    now = datetime.now(timezone.utc)

    rand_minutes = random.uniform(
        settings.ACCESS_TOKEN_MIN_MINUTES,
        settings.ACCESS_TOKEN_MAX_MINUTES,
    )
    exp = now + timedelta(minutes=rand_minutes)

    payload = {
        "sub": str(user_id),
        "type": "access",
        "scopes": scopes,
        "jti": str(uuid4()),
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
        "iss": settings.ISSUER,
        "stagger": {
            "issued_at": int(now.timestamp()),
            "exp_in_minutes": rand_minutes,
        },
    }

    return jwt.encode(
        payload,
        load_private_key(),
        algorithm=ALGORITHM,
        headers={"kid": "main-key"} 
    )


# ------------------------------------------------------------
# CREATE REFRESH TOKEN
# ------------------------------------------------------------
def create_refresh_token(user_id: int):
    now = datetime.now(timezone.utc)
    exp = now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    jti = str(uuid4())

    payload = {
        "sub": str(user_id),
        "type": "refresh",
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
        "iss": settings.ISSUER,
        "jti": jti,
    }

    token = jwt.encode(
        payload,
        load_private_key(),
        algorithm=ALGORITHM,
        headers={"kid": "main-key"} 
    )
    return token, jti, exp


# ------------------------------------------------------------
# DECODE JWT USING PUBLIC KEY
# ------------------------------------------------------------
def decode_jwt(token: str) -> Optional[Dict[str, Any]]:
    try:
        return jwt.decode(
            token,
            load_public_key(),
            algorithms=[ALGORITHM],
            issuer=settings.ISSUER,
        )
    except JWTError:
        return None


# ------------------------------------------------------------
# JWKS (JWK Representation of Public Key)
# ------------------------------------------------------------
def get_jwks() -> Dict[str, Any]:
    pub = load_public_key()
    public_key = serialization.load_pem_public_key(pub.encode())

    numbers = public_key.public_numbers()

    def b64(n):
        return base64.urlsafe_b64encode(n).rstrip(b"=").decode()

    return {
        "keys": [
            {
                "kty": "RSA",
                "alg": "RS256",
                "kid": "main-key",   # MUST MATCH THE HEADER !!!!!
                "use": "sig",
                "n": b64(numbers.n.to_bytes(256, "big")),
                "e": b64(numbers.e.to_bytes(3, "big")),
            }
        ]
    }


# ------------------------------------------------------------
# DELETE RSA KEYS ON SHUTDOWN
# ------------------------------------------------------------
def delete_rsa_keys():
    if PRIVATE_KEY_PATH.exists():
        PRIVATE_KEY_PATH.unlink()
        print("🗑️ Deleted private key")

    if PUBLIC_KEY_PATH.exists():
        PUBLIC_KEY_PATH.unlink()
        print("🗑️ Deleted public key")

    print("❌ RSA keypair destroyed — all tokens invalidated")
