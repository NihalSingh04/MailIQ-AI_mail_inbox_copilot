from pydantic import BaseModel


class InternshipResponse(BaseModel):
    analysis: str