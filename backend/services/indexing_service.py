from agents.email_classisfication_agent import classify_email
from models.chunk import Chunk
from rag.chunker import chunk_email
from rag.embeddings import generate_embeddings
from rag.vectorstore import add_chunk


MAX_EMAILS_TO_INDEX = 30
MAX_EMAILS_TO_CLASSIFY = 10


def index_emails(
    emails,
    collection_name: str,
):
    total_chunks = 0

    # Only work on the latest 100 emails
    emails_to_index = emails[:MAX_EMAILS_TO_INDEX]

    print(f"Indexing {len(emails_to_index)} emails...")

    for email_index, email in enumerate(emails_to_index):

        # Skip emails without a body
        if not email.email_body:
            continue

        # Only classify the first 10 emails
        if email_index < MAX_EMAILS_TO_CLASSIFY:

            category = classify_email(
                email.subject,
                email.sender,
                email.email_body,
            )

        else:

            category = "GENERAL"

        # Split email into chunks
        chunks = chunk_email(email.email_body)

        total_chunks += len(chunks)

        # Store every chunk
        for chunk_index, chunk_text in enumerate(chunks):

            chunk = Chunk(
                chunk_id=f"{email.id}_chunk_{chunk_index}",
                chunk_index=chunk_index,
                total_chunks=len(chunks),
                text=chunk_text,
                token_count=len(chunk_text.split()),

                email_id=email.id,
                thread_id=email.thread_id,
                message_id=email.message_id,

                subject=email.subject,
                sender=email.sender,
                recipients=email.recipients,
                date=email.date,

                category=category,
                labels=email.labels,

                has_attachment=len(email.attachments) > 0,

                attachment_names=[
                    attachment.filename
                    for attachment in email.attachments
                ],
            )

            embedding = generate_embeddings(chunk.text)

            add_chunk(
                collection_name=collection_name,
                chunk=chunk,
                embedding=embedding,
            )

    print("=" * 60)
    print(f"Emails Indexed      : {len(emails_to_index)}")
    print(f"Emails Classified   : {min(MAX_EMAILS_TO_CLASSIFY, len(emails_to_index))}")
    print(f"Chunks Indexed      : {total_chunks}")
    print("=" * 60)

    return total_chunks