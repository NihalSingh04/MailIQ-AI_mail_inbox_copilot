import re

def normalize_email_body(
    text_body: str,
    clean_html: str
) -> str:

    # Prefer text/plain when available
    if (
        text_body
        and len(text_body.strip()) > 100
    ):
        body = text_body

    # Otherwise use cleaned HTML
    elif clean_html:

        # Ignore giant HTML templates
        if len(clean_html) > 20000:
            return ""

        body = clean_html

    else:
        return ""

    # Remove image placeholders
    body = re.sub(
        r"\[image:.*?\]",
        "",
        body,
        flags=re.IGNORECASE
    )

    # Remove zero-width characters
    body = re.sub(
        r'[\u200b\u200c\u200d\ufeff]',
        '',
        body
    )

    body = re.sub(
        r"\xa0+",
        " ",
        body
    )

    # Convert CRLF -> LF
    body = body.replace(
        "\r\n",
        "\n"
    )

    body = body.replace(
        "\r",
        "\n"
    )

    # Remove excessive spaces
    body = re.sub(
        r"[ \t]+",
        " ",
        body
    )

    # Collapse excessive blank lines
    body = re.sub(
        r"\n\s*\n+",
        "\n\n",
        body
    )

    return body.strip()