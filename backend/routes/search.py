"""
this route is responsible for search fascilites in the project, from getting the queries to searching it in the 
database
"""

from fastapi import APIRouter

from rag.retriever import search_emails

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(query:str):
    return search_emails(query);
    