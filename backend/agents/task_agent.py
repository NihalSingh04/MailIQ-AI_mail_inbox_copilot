from core.llm import client
from core.config import MODEL_NAME
from core.prompts import TASK_PROMPT

def extract_tasks(email_text: str):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=TASK_PROMPT.format(email=email_text)
    )

    return response.text