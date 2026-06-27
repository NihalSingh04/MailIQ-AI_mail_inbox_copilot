from core.llm import client
from core.config import MODEL_NAME
from core.prompts import SUMMARY_PROMPT

from services.generate_context import generate_email_context

def summarize_email(query_text:str,email_list:list):

    email_context=generate_email_context(email_list)

    response=client.models.generate_content(
        model=MODEL_NAME,
        contents=SUMMARY_PROMPT.format(query=query_text, context = email_context)
    )

    response_text=response.candidates[0].content.parts[0].text
    return response_text
    