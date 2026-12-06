
import json

from app.providers.generation.ollama_provider import OllamaProvider
from app.schemas.meeting_minutes import MeetingMinutes


provider = OllamaProvider()

transcript = """
The team discussed the website launch.

Ahmed will finish the frontend by Friday.

Sara will prepare the testing plan.

No decisions were made during this meeting.
"""

result = provider.generate(transcript)

# Parse the JSON response
minutes_data = json.loads(result)

# Validate it against our Pydantic model
minutes = MeetingMinutes.model_validate(minutes_data)

print("\nGenerated Meeting Minutes:\n")
print(minutes.model_dump_json(indent=2))
