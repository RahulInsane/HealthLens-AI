from fastapi import FastAPI
from backend.app.api.v1.router import api_router

from backend.app.core.config import DATABASE_URL

from backend.app.database.database import engine, Base

# Import models so SQLAlchemy knows about them
from backend.app.models.user_model import User


app = FastAPI(
    title="HealthLens AI",
    version="1.0.0",
    description="AI-powered Multi Disease Prediction Platform"
)

app.include_router(
    api_router,
    prefix="/api/v1"
)


# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Backend is running successfully 🚀",
        "database": DATABASE_URL
    }