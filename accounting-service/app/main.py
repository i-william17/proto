from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.jwks import jwks_cache
from app.api.routes.invoices import router as invoices_router

settings = get_settings()

app = FastAPI(title=settings.PROJECT_NAME)


@app.on_event("startup")
def preload_jwks():
    # So the first request is fast
    try:
        jwks_cache.load()
    except Exception as e:
        print(f"⚠️ Could not preload JWKS on startup: {e}")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # relax for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(invoices_router)


@app.get("/")
def root():
    return {"message": "Accounting Service up"}
