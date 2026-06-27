from core.llm import client
from core.config import MODEL_NAME
from core.prompts import MEETING_PROMPT

from services.generate_context import generate_email_context

def extract_meeting(query_text:str,email_list: list):

    email_context=generate_email_context(email_list)
    
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=MEETING_PROMPT.format(query=query_text,context=email_context)
    )

    return response.text