from fastapi import FastAPI

from app.api.routes import health, meetings

app = FastAPI(
    title="AI Meeting Minutes API",
    description="Local AI-powered meeting transcription and minutes generation.",
    version="0.1.0",
)

app.include_router(
    health.router,
    prefix="/api/v1",
    tags=["Health"],
)

app.include_router(
    meetings.router,
    prefix="/api/v1/meetings",
    tags=["Meetings"],
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to AI Meeting Minutes API"
    }