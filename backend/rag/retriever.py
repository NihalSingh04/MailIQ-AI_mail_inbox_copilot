from rag.embeddings import (
    generate_embeddings
)

from rag.vectorstore import (
    search_by_embedding
)


def search_emails(
    query: str,
    category:str
):
    embedding = generate_embeddings(
        query
    )
    results = search_by_embedding(
        embedding,category
    )

    emails = []

    for doc, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        emails.append({
            "content": doc,
            "metadata": metadata
        })

    return emails