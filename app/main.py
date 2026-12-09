
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
from app.config import APP_NAME, APP_VERSION
from app.routers.transfers import router as transfers_router


# Create the FastAPI application first
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="API for managing Wiremit money transfers."
)


# Register the transfer routes
app.include_router(transfers_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Wiremit Transfer Service",
        "version": APP_VERSION
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "database": "disconnected"
            }
        )
