
from datetime import datetime
from enum import Enum


from pydantic import BaseModel, Field


class MeetingStatus(str, Enum):
    UPLOADED = "uploaded"
    TRANSCRIBING = "transcribing"
    TRANSCRIBED = "transcribed"
    FAILED = "failed"


class MeetingResponse(BaseModel):
    id: str
    filename: str
    status: MeetingStatus
    created_at: datetime


class MeetingTranscriptResponse(BaseModel):
    id: str
    status: MeetingStatus
    transcript: dict | None = None



class TranscriptUpdateRequest(BaseModel):
    text: str = Field(min_length=1)
    segments: list[dict] = Field(default_factory=list)