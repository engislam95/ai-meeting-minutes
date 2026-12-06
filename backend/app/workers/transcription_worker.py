
import traceback

from pathlib import Path

from app.schemas.meeting import MeetingStatus
from app.services.meeting_service import (
    update_meeting_status,
    update_meeting_transcription,
)
from app.providers.transcription.huggingface_whisper import (
    HuggingFaceWhisperProvider,
)


def transcribe_meeting(meeting_id: str, audio_path: Path) -> None:
    try:
        # Mark the meeting as currently being transcribed
        update_meeting_status(
            meeting_id,
            MeetingStatus.TRANSCRIBING,
        )

        # Load Whisper and transcribe the audio
        provider = HuggingFaceWhisperProvider()
        result = provider.transcribe(audio_path)

        # Save the transcription result
        update_meeting_transcription(
            meeting_id,
            result,
        )

    except Exception as error:
        update_meeting_status(
            meeting_id,
            MeetingStatus.FAILED,
        )

        print(f"Transcription failed for meeting {meeting_id}: {error}")
        traceback.print_exc()
