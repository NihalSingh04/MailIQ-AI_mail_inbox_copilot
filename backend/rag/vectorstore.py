import chromadb

from models.chunk import Chunk


client = chromadb.PersistentClient(
    path="vector_db"
)

_collection_cache: dict[str, chromadb.Collection] = {}


def get_collection(collection_name: str):
    """
    Returns the ChromaDB collection for the current session.
    Collections are cached to avoid repeated lookups.
    """
    if collection_name not in _collection_cache:
        _collection_cache[collection_name] = client.get_or_create_collection(
            name=collection_name
        )

    return _collection_cache[collection_name]


def add_chunk(
    collection_name: str,
    chunk: Chunk,
    embedding: list[float],
) -> None:
    """
    Store a single chunk in the session's ChromaDB collection.
    """

    collection = get_collection(collection_name)

    existing = collection.get(
        ids=[chunk.chunk_id]
    )

    if existing["ids"]:
        return

    collection.add(
        ids=[chunk.chunk_id],
        documents=[chunk.text],
        embeddings=[embedding],
        metadatas=[
            {
                "email_id": chunk.email_id,
                "thread_id": chunk.thread_id,
                "message_id": chunk.message_id,
                "subject": chunk.subject,
                "sender": chunk.sender,
                "recipients": ",".join(chunk.recipients),
                "date": chunk.date,
                "category": chunk.category,
                "labels": ",".join(chunk.labels),
                "chunk_index": chunk.chunk_index,
                "total_chunks": chunk.total_chunks,
                "token_count": chunk.token_count,
                "has_attachment": chunk.has_attachment,
                "attachment_names": ",".join(chunk.attachment_names),
            }
        ],
    )


def search_by_embedding(
    collection_name: str,
    embedding: list[float],
    category: str | None = None,
    n_results: int = 3,
):
    """
    Perform semantic search on the session's collection.
    """

    collection = get_collection(collection_name)

    if category:
        return collection.query(
            query_embeddings=[embedding],
            where={"category": category},
            n_results=n_results,
        )

    return collection.query(
        query_embeddings=[embedding],
        n_results=n_results,
    )