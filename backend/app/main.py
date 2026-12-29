
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="KM AI Core",
    description="Moteur central de KM Technologies",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "company": "KM Technologies",
        "service": "KM AI Core",
        "status": "running",
        "message": "Bienvenue dans KM AI Core"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "KM AI Core",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
