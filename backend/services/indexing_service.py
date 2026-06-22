from rag.embeddings import generate_embedding
from rag.vectorstore import add_email


def index_emails(emails):

    text_to_embed=f"""
    Subject:{email.subject}
    Sender:{email.sender}
    Body:{email.body}
    Date:{email.date}
    """

    for email in emails:

        if not email.body:
            continue

        embedding = generate_embedding(
            text_to_embed
        )

        add_email(
            email,
            embedding
        )