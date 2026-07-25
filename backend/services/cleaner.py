import re


def clean_llm_response(text: str) -> str:
    """
    Removes reasoning blocks and returns only the final answer.
    """

    if not text:
        return ""

    # Remove <think>...</think>
    text = re.sub(
        r"<think>.*?</think>",
        "",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )

    return text.strip()