from core.llm import client
from core.config import MODEL_NAME
from core.prompts import SUMMARY_PROMPT
def summarize_email(email_text:str):
    response=client.models.generate_content(
        model=MODEL_NAME,
        contents=SUMMARY_PROMPT.format(email=email_text)
    )

    response_text=response.candidates[0].content.parts[0].text
    return response_text
    