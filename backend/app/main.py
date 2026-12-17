from fastapi import FastAPI

from backend.app.core.config import settings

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
