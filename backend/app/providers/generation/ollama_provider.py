
import json
from urllib.request import Request, urlopen

from app.providers.generation.base import GenerationProvider
from app.schemas.meeting_minutes import MeetingMinutes

from app.schemas.meeting_extraction import MeetingExtraction

class OllamaProvider(GenerationProvider):

    def __init__(
        self,
        model: str = "llama3.2:latest",
        base_url: str = "http://localhost:11434",
    ):
        self.model = model
        self.base_url = base_url

    def generate(self, transcript: str) -> str:

        system_prompt = """
        You are a professional AI meeting minutes assistant.

        Analyze the provided meeting transcript and extract accurate information.

        Rules:
        1. Summarize the main discussion points.
        2. Extract only decisions explicitly made during the meeting.
        3. Identify action items and their responsible owners.
        4. Include deadlines only when explicitly mentioned.
        5. Never invent attendees, dates, decisions, or deadlines.
        6. Use null when optional information is unknown.
        7. Use empty lists when no items exist.
        8. Distinguish between decisions and action items.
        9. Return data matching the provided JSON schema.
        10. A statement assigning work to someone is an action item, not a decision.
        11. A decision represents an explicit agreement or choice made during the meeting.
        12. Preserve deadlines exactly as stated, even if they are relative dates such as Friday or next week.
        13. Do not omit action items simply because they are phrased as commitments rather than direct instructions.
        """

        schema = MeetingMinutes.model_json_schema()

        print("\n--- SCHEMA SENT TO OLLAMA ---")
        print(json.dumps(schema, indent=2))

        print("\n--- SYSTEM PROMPT ---")
        print(system_prompt)

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": transcript,
                },
            ],
            "format": schema,
            "stream": False,
        }

        request = Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["message"]["content"]


    def extract(self, transcript: str) -> str:

      
            
        system_prompt = """
        You are an accurate meeting information extraction assistant.

        Extract structured information using ONLY facts explicitly stated
        in the transcript.

        RULES:

        1. TOPIC:
        Identify the main subject of the meeting.

        2. DISCUSSION POINTS:
        Extract actual subjects discussed, including problems,
        concerns, updates, and proposals.
        Do not invent additional discussion.

        3. DECISIONS:
        Extract decisions only when the transcript explicitly establishes
        that a choice, agreement, approval, or course of action was made
        or adopted during the meeting.

        Distinguish decisions from individual responsibilities and action
        items. An individual's commitment or assignment to complete a task
        does not, by itself, constitute a meeting decision.

        Do not infer agreement or approval from discussions, suggestions,
        proposals, or individual intentions.

        If no explicit decisions are established, return an empty array.
        Never duplicate an action item as a decision.

        4. ACTION ITEMS:
        Extract every explicitly assigned task or commitment.
        Preserve the responsible person's name exactly.
        Preserve the complete deadline phrase exactly as spoken.

        5. ATTENDEES — STRICT RULE:
        Only include people explicitly identified as attending
        the meeting.
        A person being assigned a task does NOT mean they attended.
        A person's name appearing in the transcript does NOT prove
        attendance.
        If attendance is not explicitly established, return null.

        6. DEADLINES — STRICT RULE:
        Preserve qualifiers such as:
        - before
        - after
        - by
        - no later than
        Never shorten or remove these qualifiers.

        7. MISSING INFORMATION:
        Use null for unknown optional fields.
        Use empty lists when no relevant items exist.

        8. NEVER:
        Invent names, attendance, dates, owners, decisions,
        or discussion points.

        Return only information supported by the transcript.

       
        """


        schema = MeetingExtraction.model_json_schema()

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": transcript},
            ],
           "format": schema,
            "stream": False,
            "options": {
                "temperature": 0,
            },
        }

        request = Request(
            f"{self.base_url}/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["message"]["content"]