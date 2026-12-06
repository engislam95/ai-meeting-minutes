from app.services.meeting_minutes_service import MeetingMinutesService


service = MeetingMinutesService()

transcript = """
Meeting topic: Website Launch.

Discussion:
The team discussed preparations for the website launch.

Action items:
1. Ahmed is responsible for finishing the frontend development by Friday.
2. Sara is responsible for preparing the testing plan.

Decisions:
No decisions were made during this meeting.
"""

minutes = service.create_minutes(transcript)

print("\nFinal Meeting Minutes:\n")
print(minutes.model_dump_json(indent=2))