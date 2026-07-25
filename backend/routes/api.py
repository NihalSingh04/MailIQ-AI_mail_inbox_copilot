"""
MailIQ API

This module exposes all public APIs for MailIQ.

Responsibilities:
- Gmail OAuth
- Inbox Synchronization
- Chat Interface
- Health Check

Business logic is delegated to the service layer.
"""

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse
from core.sessions import session_manager

from gmail.oauth_service import (
    create_google_flow,
    oauth_store,
    current_credentials,
)

from models.chat import ChatRequest, ChatResponse

from services.inbox_service import sync_inbox
from services.chat_service import chat_with_mailiq


router = APIRouter(
    prefix="/api",
    tags=["MailIQ"],
)


# ============================================================
# Health Check
# ============================================================

@router.get("/health")
def health():
    return {
        "status": "healthy"
    }


# ============================================================
# Gmail OAuth
# ============================================================

@router.get("/auth/login")
def login():

    flow = create_google_flow()

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    # Create a new MailIQ session
    session_id = session_manager.create_session()

    # Store OAuth state
    oauth_store[state] = {
        "code_verifier": flow.code_verifier,
        "session_id": session_id,
    }

    return RedirectResponse(url=authorization_url)



@router.get("/auth/callback")

def callback(request: Request):

    state = request.query_params.get("state")

    oauth_data = oauth_store.get(state)

    if oauth_data is None:

        raise HTTPException(

            status_code=400,

            detail="Invalid OAuth state."

        )

    session_id = oauth_data["session_id"]

    session = session_manager.get_session(session_id)

    if session is None:

        raise HTTPException(

            status_code=401,

            detail="Invalid session."

        )

    flow = create_google_flow()

    flow.oauth2session._state = state

    flow.code_verifier = oauth_data["code_verifier"]

    flow.fetch_token(

        authorization_response=str(request.url)

    )

    session.credentials = flow.credentials

    del oauth_store[state]

    response = RedirectResponse(

        url="http://localhost:5173/chat"

    )

    response.set_cookie(

        key="mailiq_session",

        value=session_id,

        httponly=True,

        secure=False,

        samesite="lax",

        path="/",

    )

    return response

# ============================================================
# Inbox Synchronization
# ============================================================

# ============================================================
# Inbox Synchronization
# ============================================================

@router.post("/sync")
def sync(request: Request, max_results: int = 20):

    session_id = request.cookies.get("mailiq_session")
    print("Cookies:", request.cookies)

    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="No active session."
        )

    session = session_manager.get_session(session_id)

    if session is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid session."
        )

    if session.credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Please connect your Gmail account first."
        )

    # Create a dedicated collection for this session (only once)
    if session.collection_name is None:
        session.collection_name = f"mailiq_{session_id}"

    indexed = sync_inbox(
        credentials=session.credentials,
        collection_name=session.collection_name,
        max_results=max_results,
    )

    session.indexed = True

    return {
        "status": "success",
        "emails_indexed": indexed,
    }

# ============================================================
# Chat
# ============================================================

@router.post("/chat")
def chat(request: Request, body: ChatRequest):

    session_id = request.cookies.get("mailiq_session")

    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="No active session."
        )

    session = session_manager.get_session(session_id)

    if session is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid session."
        )

    if not session.indexed:
        raise HTTPException(
            status_code=400,
            detail="Inbox has not been indexed."
        )

    return chat_with_mailiq(
        query=body.query,
        session=session,
    )