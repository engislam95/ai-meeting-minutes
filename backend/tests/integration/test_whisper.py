
from pathlib import Path

from app.providers.transcription.huggingface_whisper import (
    HuggingFaceWhisperProvider,
)

audio_path = Path("storage/audio/Recording.m4a")

provider = HuggingFaceWhisperProvider()

result = provider.transcribe(audio_path)

print("\nTRANSCRIPTION RESULT:\n")
print(result["text"])

print("\nTIMESTAMPED SEGMENTS:\n")
for segment in result["segments"]:
    print(segment)
