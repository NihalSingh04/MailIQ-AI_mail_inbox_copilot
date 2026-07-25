from dataclasses import dataclass, field
from typing import Any
import uuid


@dataclass
class MailIQSession:
    credentials: Any | None = None
    collection_name: str | None = None
    indexed: bool = False
    chat_history: list = field(default_factory=list)


class SessionManager:

    def __init__(self):
        self.sessions = {}

    def create_session(self):
        session_id = str(uuid.uuid4())

        self.sessions[session_id] = MailIQSession()

        return session_id

    def get_session(self, session_id: str):

        return self.sessions.get(session_id)

    def delete_session(self, session_id: str):

        self.sessions.pop(session_id, None)


session_manager = SessionManager()