from pydantic import BaseModel, Field


class Chunk(BaseModel):
    # ---------- Chunk Information ----------
    chunk_id: str
    chunk_index: int
    total_chunks: int
    text: str
    token_count: int

    # ---------- Parent Email ----------
    email_id: str
    thread_id: str
    message_id: str
    subject: str
    sender: str
    recipients: list[str]
    date: str

    # ---------- Retrieval Metadata ----------
    category: str | None = None
    labels: list[str] = Field(default_factory=list)

    # ---------- Attachments ----------
    has_attachment: bool = False
    attachment_names: list[str] = Field(default_factory=list)