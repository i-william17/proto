from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_jwt,
)
from app.db.session import get_db
from app.models.user import User
from app.models.token import RefreshToken
from app.schemas.user import UserCreate, UserRead
from app.schemas.auth import LoginRequest, TokenPair, RefreshRequest

router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer()


# -------------------------------------------------------------
# REGISTER
# -------------------------------------------------------------
@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        email=payload.email,
        hashed_password=hash_password(payload.password),
        roles="user",
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# -------------------------------------------------------------
# LOGIN
# -------------------------------------------------------------
@router.post("/login", response_model=TokenPair)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    scopes = ["accounting.read"]  # static for now

    access_token = create_access_token(user.id, scopes=scopes)
    refresh_token, jti, exp = create_refresh_token(user.id)

    # save refresh token
    rt = RefreshToken(
        jti=jti,
        user_id=user.id,
        expires_at=exp,
        revoked=False,
    )
    db.add(rt)
    db.commit()

    return TokenPair(access_token=access_token, refresh_token=refresh_token)


# -------------------------------------------------------------
# REFRESH TOKENS (ROTATION)
# -------------------------------------------------------------
@router.post("/refresh", response_model=TokenPair)
def refresh_tokens(payload: RefreshRequest, db: Session = Depends(get_db)):
    # Decode provided refresh token
    data = decode_jwt(payload.refresh_token)
    if not data or data.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    jti = data.get("jti")
    sub = data.get("sub")

    if not jti or not sub:
        raise HTTPException(status_code=401, detail="Invalid refresh token payload")

    # Lookup stored refresh token
    rt = db.query(RefreshToken).filter(RefreshToken.jti == jti).first()
    if not rt or rt.revoked:
        raise HTTPException(
            status_code=401, 
            detail="Refresh token revoked or invalid"
        )

    # --- FIX: Ensure expires_at is timezone-aware before comparing ---
    exp = rt.expires_at
    if exp.tzinfo is None:
        exp = exp.replace(tzinfo=timezone.utc)

    if exp < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=401,
            detail="Refresh token expired"
        )

    # Load user
    user = db.get(User, int(sub))
    if not user or not user.is_active:
        raise HTTPException(
            status_code=401, 
            detail="User not found or inactive"
        )

    # 🔐 ROTATE OLD REFRESH TOKEN
    rt.revoked = True

    scopes = ["accounting.read"]

    # Generate new token pair
    access_token = create_access_token(user.id, scopes=scopes)
    new_refresh_token, new_jti, new_exp = create_refresh_token(user.id)

    # Ensure new_exp is timezone-aware before saving
    if new_exp.tzinfo is None:
        new_exp = new_exp.replace(tzinfo=timezone.utc)

    new_rt = RefreshToken(
        jti=new_jti,
        user_id=user.id,
        expires_at=new_exp,
        revoked=False,
    )

    db.add(new_rt)
    db.commit()

    return TokenPair(
        access_token=access_token,
        refresh_token=new_refresh_token
    )


# -------------------------------------------------------------
# ME (GET CURRENT USER)
# -------------------------------------------------------------
@router.get("/me", response_model=UserRead)
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    token = credentials.credentials
    data = decode_jwt(token)

    if not data or data.get("type") != "access":
        raise HTTPException(status_code=401, detail="Invalid or expired access token")

    user_id = int(data.get("sub"))
    user = db.get(User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


# -------------------------------------------------------------
# VERIFY TOKEN (CALLED BY MICROSERVICES)
# -------------------------------------------------------------
@router.post("/verify")
def verify_token(payload: dict):
    token = payload.get("token")
    if not token:
        raise HTTPException(status_code=400, detail="Token missing")

    data = decode_jwt(token)

    if not data or data.get("type") != "access":
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return data
