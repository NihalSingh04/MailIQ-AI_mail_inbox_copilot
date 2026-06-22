from bs4 import BeautifulSoup, Comment

from bs4 import BeautifulSoup

def html_to_text(html: str) -> str:

    if not html:
        return ""

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    return soup.get_text(
        separator="\n",
        strip=True
    )

def clean_html(html: str) -> str:
    if not html:
        return ""

    soup = BeautifulSoup(html, "html.parser")

    # Remove useless tags
    for tag in soup([
        "script",
        "style",
        "head",
        "meta",
        "noscript",
        "svg"
    ]):
        tag.decompose()

    # Remove comments
    for comment in soup.find_all(
        string=lambda text: isinstance(text, Comment)
    ):
        comment.extract()

    # Remove hidden elements
    for tag in soup.find_all(True):

        if tag.attrs is None:
            print("BROKEN TAG FOUND:")
            print(type(tag))
            print(tag)
    for tag in soup.find_all(True):

        attrs = tag.attrs or {}

        style = (
            attrs.get("style", "")
        ).lower()

        if (
            "display:none" in style
            or "visibility:hidden" in style
            or "font-size:0" in style
            or "opacity:0" in style
            or "mso-hide:all" in style
        ):
            tag.decompose()
            continue

        if "hidden" in attrs:
            tag.decompose()
    return str(soup)