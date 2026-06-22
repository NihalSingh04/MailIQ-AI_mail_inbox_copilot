from pydantic import BaseModel


class MeetingResponse(BaseModel):
    meeting_details: str