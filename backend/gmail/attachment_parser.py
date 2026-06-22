from models.email import Attachment

def extract_attachments(parts: list) -> list[Attachment]:
    """
    Extract attachment metadata from Gmail payload.
    """
    attachments = []

    if not parts:
        return attachments

    for part in parts:
        filename = part.get("filename")
        if filename:
            body = part.get("body", {})
            attachments.append(
                Attachment(
                    filename=filename,
                    mime_type=part.get("mimeType"),
                    attachment_id=body.get("attachmentId"),
                    size=body.get("size"),
                )
            )

        if "parts" in part:
            attachments.extend(
                extract_attachments(part["parts"])
            )
    return attachments