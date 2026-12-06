from app.providers.generation.ollama_provider import OllamaProvider
from app.schemas.meeting_extraction import MeetingExtraction
from app.schemas.meeting_minutes import MeetingMinutes
from app.services.minutes_generator import generate_minutes


class MeetingMinutesService:

    def __init__(self):
        self.provider = OllamaProvider()

    def create_minutes(self, transcript: str) -> MeetingMinutes:

        # Stage 1: Extract structured information using the LLM
        extraction_result = self.provider.extract(transcript)

        print("\nRaw extraction result from Ollama:")
        print(extraction_result)

        # Stage 2: Validate the extracted JSON
        extraction = MeetingExtraction.model_validate_json(
            extraction_result
        )

        # Stage 3: Generate final meeting minutes
        minutes = generate_minutes(extraction)

        return minutes