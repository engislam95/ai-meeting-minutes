import json

from app.providers.generation.ollama_provider import OllamaProvider
from app.schemas.meeting_extraction import MeetingExtraction


provider = OllamaProvider()

transcript = """
We need to discuss the website launch.

Ahmed will finish the frontend development by Friday.
Sara will prepare the testing plan before next Monday.

We agreed to launch the website next Wednesday,
provided that testing is completed successfully.

The team also discussed some performance issues
on the homepage. We need to investigate those issues
before the launch.

"""

result = provider.extract(transcript)

extraction_data = json.loads(result)

extraction = MeetingExtraction.model_validate(extraction_data)

print("\nExtracted Meeting Information:\n")
print(extraction.model_dump_json(indent=2))