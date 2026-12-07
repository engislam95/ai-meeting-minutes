from fastapi import FastAPI

from app.api.routes import health, meetings

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Meeting Minutes API",
    description="Local AI-powered meeting transcription and minutes generation.",
    version="0.1.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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