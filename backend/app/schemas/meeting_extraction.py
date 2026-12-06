
from pydantic import BaseModel, Field, field_validator


class ExtractedActionItem(BaseModel):
    task: str = Field(
        description="The specific task or commitment."
    )
    owner: str | None = Field(
        description="The explicitly identified person responsible, or null if unknown."
    )
    deadline: str | None = Field(
        description="The deadline exactly as stated, or null if none was mentioned."
    )

    @field_validator("owner", "deadline", mode="before")
    @classmethod
    def normalize_unknown_values(cls, value):
        if isinstance(value, str) and value.strip().lower() in {
            "none",
            "null",
            "unknown",
            "n/a",
        }:
            return None

        return value


class MeetingExtraction(BaseModel):
    topic: str | None = Field(
        description="The main meeting topic, or null if unknown."
    )
    discussion_points: list[str] = Field(
        description="All meaningful topics discussed."
    )
    decisions: list[str] = Field(
        description="Explicit decisions and agreements."
    )
    action_items: list[ExtractedActionItem] = Field(
        description="All assigned tasks and commitments."
    )
    attendees: list[str] | None = Field(
        description="Explicitly identified attendees, or null if unknown."
    )
