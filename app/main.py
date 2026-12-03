from fastapi import FastAPI
from datetime import datetime, timezone
import os

app = FastAPI(
    title="IntelliOps API",
    description="End-to-End DevOps Automation Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to IntelliOps",
        "status": "running",
        "project": "DevOps Automation Platform"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/info")
def application_info():
    return {
        "application": "IntelliOps API",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development")
    }
