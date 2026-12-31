
from fastapi import FastAPI

app = FastAPI(
    title="Welltrace AI Service",
    description="AI-powered services for Jobs-Look",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welltrace AI Service is running!"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }
