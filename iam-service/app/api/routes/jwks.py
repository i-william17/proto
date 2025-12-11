from fastapi import APIRouter
from app.core.security import get_jwks

router = APIRouter(
    prefix="/.well-known",
    tags=["jwks"]
)

@router.get("/jwks.json")
def jwks():
    return get_jwks()
