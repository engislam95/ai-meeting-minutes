
import uuid

from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.schemas.meeting import (
    MeetingResponse,
    MeetingTranscriptResponse,
    TranscriptUpdateRequest,
)

from app.services.meeting_service import (
    STORAGE_DIR,
    create_meeting,
    get_meeting,
    update_meeting_transcription,
)

from fastapi import BackgroundTasks
from app.workers.transcription_worker import transcribe_meeting


from app.schemas.meeting_minutes import MeetingMinutes
from app.services.meeting_service import update_meeting_minutes
from app.services.meeting_minutes_service import MeetingMinutesService

from fastapi import Response

router = APIRouter()

ALLOWED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".ogg", ".flac"}
MAX_FILE_SIZE = 100 * 1024 * 1024


@router.post(
    "/",
    response_model=MeetingResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def upload_meeting(background_tasks: BackgroundTasks,
    file: UploadFile = File(...),):
    original_filename = Path(file.filename or "").name
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format.",
        )

    meeting_id = str(uuid.uuid4())
    audio_path = STORAGE_DIR / f"{meeting_id}{extension}"

    file_size = 0

    try:
        with audio_path.open("wb") as audio_file:
            while chunk := await file.read(1024 * 1024):
                file_size += len(chunk)

                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="Audio file exceeds the 100 MB limit.",
                    )

                audio_file.write(chunk)

        meeting = create_meeting(
            meeting_id=meeting_id,
            filename=original_filename,
            audio_path=audio_path,
        )

        background_tasks.add_task(
            transcribe_meeting,
            meeting_id,
            audio_path,
        )

        return meeting

    except Exception:
        audio_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()


@router.get("/{meeting_id}/status")
async def get_meeting_status(meeting_id: str):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    return {
        "id": meeting["id"],
        "status": meeting["status"],
    }



@router.get(
    "/{meeting_id}/transcript",
    response_model=MeetingTranscriptResponse,
)
async def get_meeting_transcript(meeting_id: str):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    return {
        "id": meeting["id"],
        "status": meeting["status"],
        "transcript": meeting["transcript"],
    }



@router.put("/{meeting_id}/transcript")
async def update_transcript(
    meeting_id: str,
    request: TranscriptUpdateRequest,
):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    updated_meeting = update_meeting_transcription(
        meeting_id,
        request.model_dump(),
    )

    return {
        "id": updated_meeting["id"],
        "status": updated_meeting["status"],
        "transcript": updated_meeting["transcript"],
    }



@router.post(
    "/{meeting_id}/minutes",
    response_model=MeetingMinutes,
    status_code=status.HTTP_201_CREATED,
)
async def generate_meeting_minutes(meeting_id: str):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    transcript = meeting.get("transcript")

    if not transcript or not transcript.get("text"):
        raise HTTPException(
            status_code=400,
            detail="Meeting transcript is not available.",
        )

    service = MeetingMinutesService()

    try:
        minutes = service.create_minutes(transcript["text"])
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate meeting minutes: {error}",
        ) from error

    update_meeting_minutes(meeting_id, minutes)

    return minutes



@router.get(
    "/{meeting_id}/minutes",
    response_model=MeetingMinutes,
)
async def get_meeting_minutes(meeting_id: str):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    minutes = meeting.get("minutes")

    if minutes is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting minutes have not been generated yet.",
        )

    return minutes


@router.get("/{meeting_id}/minutes/export")
async def export_meeting_minutes(
    meeting_id: str,
    format: str = "markdown",
):
    meeting = get_meeting(meeting_id)

    if meeting is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting not found.",
        )

    minutes = meeting.get("minutes")

    if minutes is None:
        raise HTTPException(
            status_code=404,
            detail="Meeting minutes have not been generated yet.",
        )

    if format != "markdown":
        raise HTTPException(
            status_code=400,
            detail="Unsupported export format.",
        )

    lines = [
        f"# {minutes.title}",
        "",
        "## Summary",
        "",
        minutes.summary or "No summary available.",
        "",
        "## Attendees",
        "",
    ]

    if minutes.attendees:
        lines.extend(f"- {name}" for name in minutes.attendees)
    else:
        lines.append("Not identified")

    lines.extend(["", "## Discussion Points", ""])

    lines.extend(
        f"- {point}" for point in minutes.discussion_points
    )

    lines.extend(["", "## Decisions", ""])

    lines.extend(
        f"- {decision}" for decision in minutes.decisions
    )

    lines.extend(["", "## Action Items", ""])

    for item in minutes.action_items:
        lines.append(f"- **Task:** {item.task}")
        lines.append(f"  - **Owner:** {item.owner or 'Unassigned'}")
        lines.append(f"  - **Deadline:** {item.deadline or 'Not specified'}")

    markdown_content = "\n".join(lines) + "\n"

    return Response(
        content=markdown_content,
        media_type="text/markdown",
        headers={
            "Content-Disposition": (
                f'attachment; filename="meeting-{meeting_id}.md"'
            )
        },
    )