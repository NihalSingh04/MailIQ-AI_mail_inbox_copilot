from core.llm import client
from core.config import MODEL_NAME
from core.prompts import INTERNSHIP_PROMPT


def analyze_internship_email(email_text: str):

    prompt = INTERNSHIP_PROMPT.format(
        email=email_text
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text