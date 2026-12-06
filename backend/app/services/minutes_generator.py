from app.schemas.meeting_extraction import MeetingExtraction
from app.schemas.meeting_minutes import ActionItem, MeetingMinutes


def generate_minutes(extraction: MeetingExtraction) -> MeetingMinutes:

    return MeetingMinutes(
        title=extraction.topic or "Meeting Minutes",
        summary=" ".join(extraction.discussion_points),
        attendees=None,
        discussion_points=extraction.discussion_points,
        decisions=extraction.decisions,
        action_items=[
            ActionItem(
                task=item.task,
                owner=item.owner,
                deadline=item.deadline,
            )
            for item in extraction.action_items
        ],
    )