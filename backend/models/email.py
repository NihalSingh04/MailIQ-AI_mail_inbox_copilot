from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class Attachment(BaseModel):
    filename: str
    mime_type: str
    attachment_id: Optional[str] = None
    size: Optional[int] = None


class Email(BaseModel):
    id: str

    thread_id: str
    message_id: str

    subject: str
    sender: str
    recipients: list[str] = Field(default_factory=list)

    date: str

    snippet: str

    email_body: Optional[str] = None

    labels: list[str] = Field(default_factory=list)

    attachments: list[Attachment] = Field(default_factory=list)