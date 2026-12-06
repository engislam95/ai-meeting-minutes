from app.schemas.meeting_extraction import MeetingExtraction
from app.services.minutes_generator import generate_minutes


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
            "deadline": "Friday",
        },
        {
            "task": "Prepare testing plan",
            "owner": "Sara",
            "deadline": None,
        },
    ],
)

minutes = generate_minutes(extraction)

print("\nGenerated Meeting Minutes:\n")
print(minutes.model_dump_json(indent=2))