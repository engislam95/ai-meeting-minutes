
from abc import ABC, abstractmethod
from pathlib import Path


class TranscriptionProvider(ABC):

    @abstractmethod
    def transcribe(self, audio_path: Path) -> dict:
        """
        Transcribe an audio file.

        Returns:
            {
                "text": "...",
                "language": "en",
                "segments": []
            }
        """
        pass
