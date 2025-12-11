from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from app.core.config import get_settings
from app.db.base import Base
from app.db.session import engine

from app.api.routes.auth import router as auth_router
from app.api.routes.jwks import router as jwks_router
from app.api.routes.verify import router as verify_router

from app.core.security import generate_rsa_keypair, delete_rsa_keys

settings = get_settings()

# Create tables
Base.metadata.create_all(bind=engine)

# Generate RSA keys on startup
generate_rsa_keypair()

app = FastAPI(title=settings.PROJECT_NAME)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(jwks_router)
app.include_router(verify_router)

@app.get("/")
def root():
    return {"message": "IAM Service up"}

@app.on_event("shutdown")
def shutdown_event():
    delete_rsa_keys()
