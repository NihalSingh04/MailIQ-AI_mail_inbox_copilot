from rag.embeddings import generate_embeddings
from rag.vectorstore import add_email
from agents.email_classisfication_agent import classify_email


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

        embedding = generate_embeddings(
            text_to_embed
        )

        category=classify_email(email)

        add_email(
            email,
            category,
            embedding
        )