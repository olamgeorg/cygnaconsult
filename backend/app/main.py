from fastapi import FastAPI

app = FastAPI(
    title="CYGNA CONSULT API",
    description="Official backend API for the CYGNA CONSULT digital ecosystem.",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "company": "CYGNA CONSULT",
        "platform": "CYGNA Digital Ecosystem",
        "version": "1.0.0",
        "status": "operational",
        "message": "Welcome to CYGNA CONSULT."
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "CYGNA CONSULT API"
    }
