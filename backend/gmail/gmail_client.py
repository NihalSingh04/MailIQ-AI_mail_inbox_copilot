from googleapiclient.discovery import build


def get_gmail_service(credentials):
    """
    Creates an authenticated Gmail API client.
    """

    service = build(
        "gmail",
        "v1",
        credentials=credentials
    )

    return service