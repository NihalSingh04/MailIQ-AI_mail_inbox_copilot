from fastapi import HTTPException

from services.orchestrator import process_query
from models.chat import ChatResponse


def chat_with_mailiq(query: str, session):

    if not session.indexed:
        raise HTTPException(
            status_code=400,
            detail="Please sync your inbox first."
        )

    result = process_query(
        query=query,
        session=session,
)

    session.chat_history.append(
        {
            "role": "user",
            "content": query,
        }
    )

    session.chat_history.append(
        {
            "role": "assistant",
            "content": result.answer,
        }
    )

    return ChatResponse(
        answer=result.answer,
        sources=result.sources,
    )