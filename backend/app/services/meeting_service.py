
import uuid
from datetime import datetime, timezone
from pathlib import Path

from app.schemas.meeting import MeetingStatus

from app.schemas.meeting_minutes import MeetingMinutes

STORAGE_DIR = Path("storage/audio")
STORAGE_DIR.mkdir(parents=True, exist_ok=True)

meetings: dict[str, dict] = {}


def create_meeting(
    meeting_id: str,
    filename: str,
    audio_path: Path,
) -> dict:
    meeting = {
        "id": meeting_id,
        "filename": filename,
        "audio_path": str(audio_path),
        "status": MeetingStatus.UPLOADED,
        "created_at": datetime.now(timezone.utc),
        "transcript": None,
        "minutes": None
    }

    meetings[meeting_id] = meeting
    return meeting


def get_meeting(meeting_id: str) -> dict | None:
    return meetings.get(meeting_id)

def update_meeting_status(
    meeting_id: str,
    status: MeetingStatus,
) -> dict | None:
    meeting = get_meeting(meeting_id)

    if meeting is None:
        return None

    meeting["status"] = status

    return meeting
    
def update_meeting_transcription(
    meeting_id: str,
    transcript: dict,
) -> dict | None:
    meeting = get_meeting(meeting_id)

    if meeting is None:
        return None

    meeting["transcript"] = transcript
    meeting["status"] = MeetingStatus.TRANSCRIBED

    return meeting


def update_meeting_minutes(
    meeting_id: str,
    minutes: MeetingMinutes,
) -> dict | None:
    meeting = get_meeting(meeting_id)

    if meeting is None:
        return None

    meeting["minutes"] = minutes

    return meeting