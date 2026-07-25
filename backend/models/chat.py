from pydantic import BaseModel


class ChatRequest(BaseModel):
    query: str

class Citation(BaseModel):
    email_id: str
    subject: str
    sender: str
    date: str

class ChatResponse(BaseModel):
    answer: str
    sources: list[Citation]

class ChatMessage(BaseModel):
    role: str
    content: str