import base64

"""
this is just extracting the header for the fetching of the mail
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

    return extracted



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