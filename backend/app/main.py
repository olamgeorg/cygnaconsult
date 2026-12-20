from fastapi import FastAPI, HTTPException
from redis.exceptions import RedisError
from sqlalchemy import text

from backend.app.api.dependencies import DatabaseSession
from backend.app.core.config import settings
from backend.app.core.redis import redis_client


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)


@app.get("/")
async def root():
    return {
        "company": "CYGNA CONSULT",
        "platform": "CYGNA Digital Ecosystem",
        "version": settings.APP_VERSION,
        "status": "operational",
        "message": "Welcome to CYGNA CONSULT."
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": settings.APP_NAME
    }


@app.get("/health/database")
def database_health(db: DatabaseSession):
    db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected",
        "service": settings.APP_NAME
    }


@app.get("/health/redis")
def redis_health():
    try:
        redis_client.ping()
        return {
            "status": "healthy",
            "redis": "connected",
            "service": settings.APP_NAME
        }
    except RedisError:
        raise HTTPException(
            status_code=503,
            detail="Redis service unavailable."
        )
