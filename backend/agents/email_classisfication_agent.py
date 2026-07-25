import re

from core.groq_llm import groq_client
from core.config import GROQ_MODEL_NAME
from core.prompts import EMAIL_CLASSIFICATION_PROMPT


VALID_CATEGORIES = [
    "JOB",
    "INTERNSHIP",
    "MEETING",
    "DEADLINE",
    "TASK",
    "PROMOTION",
    "PERSONAL",
    "FINANCE",
    "ACADEMIC",
    "NEWSLETTER",
    "BANKING",
    "SECURITY",
    "SPAM",
    "OTHER",
]


CATEGORY_PRIORITY = [
    "JOB",
    "INTERNSHIP",
    "MEETING",
    "DEADLINE",
    "TASK",
    "FINANCE",
    "BANKING",
    "SECURITY",
    "ACADEMIC",
    "PROMOTION",
    "NEWSLETTER",
    "PERSONAL",
    "SPAM",
    "OTHER",
]


def classify_email(subject: str, sender: str, body: str) -> str:

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": EMAIL_CLASSIFICATION_PROMPT.format(
                    subject=subject,
                    sender=sender,
                    body=body[:1000],
                ),
            }
        ],
    )

    output = response.choices[0].message.content.upper().strip()

    # Remove <think>...</think> if present
    output = re.sub(
        r"<THINK>.*?</THINK>",
        "",
        output,
        flags=re.DOTALL,
    ).strip()

    # Find all valid categories present
    found_categories = []

    for category in VALID_CATEGORIES:
        if re.search(rf"\b{category}\b", output):
            found_categories.append(category)

    # No valid category
    if not found_categories:
        return "OTHER"

    # Choose one deterministically
    for category in CATEGORY_PRIORITY:
        if category in found_categories:
            return category

    return "OTHER"