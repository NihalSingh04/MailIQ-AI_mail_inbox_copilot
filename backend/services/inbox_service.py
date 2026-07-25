from gmail.fetch_gmails import fetch_recent_emails
from services.indexing_service import index_emails


def sync_inbox(
    credentials,
    collection_name: str,
    max_results: int,
) -> int:
    """
    Synchronize the user's Gmail inbox.

    Workflow:
    1. Fetch emails from Gmail.
    2. Chunk and classify emails.
    3. Generate embeddings.
    4. Store chunks in the session's ChromaDB collection.

    Returns:
        Number of emails fetched and indexed.
    """

    emails = fetch_recent_emails(
        credentials=credentials,
        max_results=max_results,
    )

    index_emails(
        emails=emails,
        collection_name=collection_name,
    )

    return len(emails)