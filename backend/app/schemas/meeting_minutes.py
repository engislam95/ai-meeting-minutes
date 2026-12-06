from pydantic import BaseModel, Field


class ActionItem(BaseModel):
    task: str = Field(
        description="A specific task that someone must complete."
    )
    owner: str | None = Field(
        default=None,
        description="The person responsible for completing the task."
    )
    deadline: str | None = Field(
        default=None,
        description="The deadline explicitly mentioned in the transcript. Preserve relative dates such as Friday or next week."
    )


class MeetingMinutes(BaseModel):
    title: str = Field(
        description="A short, descriptive title representing the actual meeting topic."
    )
    summary: str = Field(
        description="A concise summary of the meeting's main discussion."
    )
    attendees: list[str] | None = Field(
        default=None,
        description="People explicitly identified as attending the meeting. Do not assume task owners attended."
    )
    discussion_points: list[str] = Field(
        default_factory=list,
        description="The main topics discussed during the meeting."
    )
    decisions: list[str] = Field(
        default_factory=list,
        description="Explicit agreements, choices, or conclusions reached during the meeting. Assignments and commitments to perform tasks are not decisions."
    )
    action_items: list[ActionItem] = Field(
        default_factory=list,
        description="Tasks or commitments assigned to people, including tasks phrased as 'will do'. Extract the owner and any explicitly mentioned deadline."
    )