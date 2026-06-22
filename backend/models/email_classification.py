from pydantic import BaseModel

class ClassificationResponse(BaseModel):
    category: str