"""
this route is responsible for search fascilites in the project, from getting the queries to searching it in the 
database
"""

from fastapi import APIRouter

from services.orchestrator import process_query
from rag.retriever import search_emails

from agents.query_classification_agent import classify_query

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(query:str):
    return process_query(query)
    