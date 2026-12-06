
from app.schemas.meeting_minutes import MeetingMinutes

minutes = MeetingMinutes(
    title="Website Launch Meeting",
    summary="Discussion about the upcoming website launch.",
    attendees=None,
    discussion_points=[
        "Website launch preparation",
        "Frontend completion",
        "Testing preparation",
    ],
    decisions=[],
    action_items=[
        {
            "task": "Complete frontend development",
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

print(minutes.model_dump_json(indent=2))
