from fastapi import FastAPI

app = FastAPI(
    title="HealthLens AI",
    version="1.0.0",
    description="AI-powered Multi Disease Prediction Platform"
)

@app.get("/")
def home():
    return {
        "message": "Backend is running successfully 🚀"
    }