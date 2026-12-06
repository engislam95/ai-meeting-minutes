from app.schemas.meeting_extraction import MeetingExtraction
from app.schemas.meeting_extraction import ExtractedActionItem


extraction = MeetingExtraction(
    topic="Website Launch",
    discussion_points=[
        "Website launch preparations were discussed."
    ],
    decisions=[],
    action_items=[
        {
            "task": "Finish frontend",
            "owner": "Ahmed",
            "deadline": "Friday"
        },
        {
            "task": "Prepare testing plan",
            "owner": "Sara",
            "deadline": None
        }
    ],
)

print(extraction.model_dump_json(indent=2))


item = ExtractedActionItem(
    task="Prepare testing plan",
    owner="Sara",
    deadline="None",
)

print(item.model_dump())