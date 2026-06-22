from datetime import date
from pydantic import BaseModel
from typing import Optional


class Attachment(BaseModel):
    filename: str
    mime_type: str
    attachment_id: Optional[str] = None
    size: Optional[int] = None


class Email(BaseModel):
    id: str
    subject: str
    sender: str
    date:str
    snippet: str
    email_body: Optional[str] = None
    attachments: list[Attachment] = []