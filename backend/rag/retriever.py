from rag.embeddings import (
    generate_embedding
)

from rag.vectorstore import (
    search_by_embedding
)


def search_emails(
    query: str
):

    embedding = generate_embedding(
        query
    )

    return search_by_embedding(
        embedding
    )