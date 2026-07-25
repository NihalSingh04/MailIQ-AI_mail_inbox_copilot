from gmail.gmail_client import get_gmail_service
from gmail.header_extractor import extract_headers
from gmail.body_decoder import extract_body, extract_html
from gmail.attachment_parser import extract_attachments
from gmail.html_cleaner import clean_html, html_to_text
from gmail.normalize_body import normalize_email_body

from models.email import Email


def get_recent_message_ids(credentials, max_results=50):
    """
    Returns recent Gmail message IDs.
    """
    service = get_gmail_service(credentials)

    response = (
        service.users()
        .messages()
        .list(
            userId="me",
            maxResults=max_results
        )
        .execute()
    )

    return response.get("messages", [])


def get_email_by_id(credentials, message_id):
    """
    Fetch one full email.
    """
    service = get_gmail_service(credentials)

    message = (
        service.users()
        .messages()
        .get(
            userId="me",
            id=message_id
        )
        .execute()
    )

    return message


def fetch_recent_emails(credentials, max_results=50):
    message_ids = get_recent_message_ids(
        credentials,
        max_results
    )

    emails = []
    for msg in message_ids:
        message = get_email_by_id(
            credentials,
            msg["id"]
        )

        headers = extract_headers(message)
        text_body = extract_body(message)
        html_body = extract_html(message)
        attachments = extract_attachments(
            message.get("payload", {}).get("parts", [])
        )
        cleaned_html = clean_html(html_body)
        html_text = html_to_text(cleaned_html)

        normalized_body = normalize_email_body(
            text_body,
            html_text
        )

        emails.append(
            Email(
                id=msg["id"],
                thread_id=message.get("threadId", ""),
                message_id=headers.get("message_id") or msg["id"],
                subject=headers.get("subject", ""),
                sender=headers.get("sender", ""),
                recipients=headers.get("recipients", []),
                date=headers.get("date", ""),
                snippet=message.get("snippet", ""),
                email_body=normalized_body or None,
                labels=message.get("labelIds", []),
                attachments=attachments,
            )
        )

    return emails