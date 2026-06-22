from core.llm import client
from core.config import MODEL_NAME
from core.prompts import JOB_PROMPT


def analyze_job_email(email_text: str):

    prompt = JOB_PROMPT.format(
        email=email_text
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text