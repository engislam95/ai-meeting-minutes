
import subprocess
from pathlib import Path

import numpy as np
import torch
from transformers import pipeline

from app.providers.transcription.base import TranscriptionProvider


class HuggingFaceWhisperProvider(TranscriptionProvider):

    def __init__(
        self,
        model_id: str = "openai/whisper-small",
    ):
        self.model_id = model_id
        self.device = 0 if torch.cuda.is_available() else -1

        self.transcriber = pipeline(
            task="automatic-speech-recognition",
            model=self.model_id,
            device=self.device,
            dtype=torch.float32,
        )

    def _load_audio(self, audio_path: Path) -> np.ndarray:
        command = [
            "ffmpeg",
            "-i", str(audio_path),
            "-f", "f32le",
            "-acodec", "pcm_f32le",
            "-ac", "1",
            "-ar", "16000",
            "-loglevel", "error",
            "pipe:1",
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            check=True,
        )

        audio = np.frombuffer(result.stdout, dtype=np.float32)

        if audio.size == 0:
            raise ValueError("Audio file contains no decodable audio.")

        return audio

    

    def transcribe(self, audio_path: Path) -> dict:
        audio = self._load_audio(audio_path)

        print(f"Audio samples: {len(audio)}")
        print(f"Audio duration: {len(audio) / 16000:.2f}s")
        print(f"Audio range: {audio.min():.4f} to {audio.max():.4f}")

        result = self.transcriber(
            {
                "raw": audio,
                "sampling_rate": 16000,
            },
            return_timestamps=False,
            generate_kwargs={
                "language": "english",
                "task": "transcribe",
                "max_new_tokens": 225,
            },
        )

        print("Raw Whisper output:", repr(result))

        return {
            "text": result["text"],
            "segments": [],
        }


