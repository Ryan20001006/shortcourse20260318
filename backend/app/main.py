from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import settings


app = FastAPI(
    title="StraitWatch API",
    version="0.1.0",
    description="Normalized geopolitical intelligence API for StraitWatch.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.api_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.get("/", tags=["meta"])
def root() -> dict[str, str]:
    return {"message": "StraitWatch API is running"}

