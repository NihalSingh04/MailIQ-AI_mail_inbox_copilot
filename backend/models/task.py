from pydantic import BaseModel


class TaskResponse(BaseModel):
    tasks: list[str]