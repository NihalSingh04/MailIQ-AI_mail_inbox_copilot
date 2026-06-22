from gmail.fetch_gmails import fetch_recent_emails
from services.indexing_service import index_emails


def sync_inbox(credentials):

    emails = fetch_recent_emails(
        credentials
    )

    index_emails(emails)

    return emails