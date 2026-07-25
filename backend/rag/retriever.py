from rag.embeddings import generate_embeddings
from rag.vectorstore import search_by_embedding


def search_chunks(
    query: str,
    collection_name: str,
    category: str | None = None,
):
    """
    Retrieve the most relevant email chunks for a query.
    """

    embedding = generate_embeddings(query)

    results = search_by_embedding(
        collection_name=collection_name,
        embedding=embedding,
        category=category,
    )

    retrieved_chunks = []

    ids = results.get("ids", [[]])[0]
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    for chunk_id, document, metadata in zip(
        ids,
        documents,
        metadatas,
    ):
        retrieved_chunks.append(
            {
                "chunk_id": chunk_id,
                "text": document,
                "metadata": metadata,
            }
        )

    print("<><><><> Retriever Executed <><><><>")

    return retrieved_chunks