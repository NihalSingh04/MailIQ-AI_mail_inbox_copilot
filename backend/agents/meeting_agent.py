from core.llm import client
from core.config import MODEL_NAME
from core.prompts import MEETING_PROMPT
def extract_meeting(email_text: str):

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=MEETING_PROMPT.format(email=email_text)
    )

    return response.text