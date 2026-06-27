from core.llm import client
from core.config import MODEL_NAME
from core.prompts import CLASSIFICATION_PROMPT

def classify_email(email_text: str):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=CLASSIFICATION_PROMPT.format(email=email_text)
    )
    return response.text