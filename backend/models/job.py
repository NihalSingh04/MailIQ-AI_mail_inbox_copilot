from pydantic import BaseModel


class JobResponse(BaseModel):
    analysis: str