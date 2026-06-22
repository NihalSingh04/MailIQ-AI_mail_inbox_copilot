import base64

def decode_body(data: str) -> str:
    if not data:
        return ""

    try:
        return base64.urlsafe_b64decode(
            data
        ).decode(
            "utf-8",
            errors="ignore"
        )
    except Exception:
        return ""

def find_mime_part(part, target_mime_type):
    """
    Recursively searches Gmail MIME tree.
    Returns decoded body when mime type is found.
    """

    if part.get("mimeType") == target_mime_type:

        data = (
            part.get("body", {})
            .get("data")
        )

        if data:
            return decode_body(data)

    for child in part.get("parts", []):

        result = find_mime_part(
            child,
            target_mime_type
        )

        if result:
            return result

    return ""

def extract_body(message):
    payload = message.get(
        "payload",
        {}
    )

    return find_mime_part(
        payload,
        "text/plain"
    )

def extract_html(message):
    payload = message.get(
        "payload",
        {}
    )

    return find_mime_part(
        payload,
        "text/html"
    )



# def extract_body(message):
#     payload = message.get("payload", {})

#     body_data = (
#         payload.get("body", {})
#         .get("data")
#     )

#     if body_data:
#         return base64.urlsafe_b64decode(
#             body_data
#         ).decode(
#             "utf-8",
#             errors="ignore"
#         )

#     parts = payload.get("parts", [])
#     for part in parts:
#         if part.get("mimeType") == "text/plain":
#             body_data = (
#                 part.get("body", {})
#                 .get("data")
#             )
#             if body_data:
#                 return base64.urlsafe_b64decode(
#                     body_data
#                 ).decode(
#                     "utf-8",
#                     errors="ignore"
#                 )
#     return ""


# def extract_html_body(message):
#     payload = message.get("payload", {})
#     parts = payload.get("parts", [])

#     for part in parts:
#         if part.get("mimeType") == "text/html":
#             body_data = (
#                 part.get("body", {})
#                 .get("data")
#             )
#             if body_data:
#                 return base64.urlsafe_b64decode(
#                     body_data
#                 ).decode(
#                     "utf-8",
#                     errors="ignore"
#                 )
                
#     return ""