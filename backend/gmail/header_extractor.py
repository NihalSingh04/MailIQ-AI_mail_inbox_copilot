from email.utils import getaddresses

"""
Extract and normalize Gmail headers.
"""


def extract_headers(message):

    headers = (
        message.get("payload", {})
        .get("headers", [])
    )

    extracted = {}

    for header in headers:

        name = header.get("name")
        value = header.get("value")

        extracted[name] = value

    recipients = [
        address
        for _, address in getaddresses(
            [extracted.get("To", "")]
        )
    ]

    return {
        "subject": extracted.get("Subject", ""),
        "sender": extracted.get("From", ""),
        "recipients": recipients,
        "date": extracted.get("Date", ""),
        "message_id": extracted.get("Message-ID", ""),
    }