from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer
from jose import jwt, JWTError
from jose.utils import base64url_decode

from app.auth.jwks_cache import jwks_cache

security = HTTPBearer()

ALGORITHM = "RS256"
ISSUER = "http://localhost:8000"


def verify_access_token(credentials = Depends(security)):
    token = credentials.credentials

    try:
        # Extract kid
        header = jwt.get_unverified_header(token)
        kid = header["kid"]

        # Fetch public key
        jwk_data = jwks_cache.get_key(kid)
        if not jwk_data:
            raise HTTPException(status_code=401, detail="Unknown signing key")

        public_key = jwt.algorithms.RSAAlgorithm.from_jwk(jwk_data)

        # Validate + decode payload
        payload = jwt.decode(
            token,
            public_key,
            algorithms=[ALGORITHM],
            issuer=ISSUER,
        )

        print("Payload:", payload)
        return payload

    except JWTError as e:
        raise HTTPException(status_code=401, detail=f"Invalid token: {str(e)}")
