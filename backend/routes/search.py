"""
This route handles natural language search queries by
passing them to the MailIQ LangGraph workflow.
"""

from fastapi import APIRouter

from services.orchestrator import process_query
from agents.query_classification_agent import classify_query
from rag.retriever import search_chunks
from services.generate_context import generate_email_context

from graph.builder import mailiq_graph

from graph.state import GraphState

from langchain_core.messages import HumanMessage


router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(
    query: str,
    conversation_id: str,
):

    return process_query(
        query=query,
        conversation_id=conversation_id,
    )

