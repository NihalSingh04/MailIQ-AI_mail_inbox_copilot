from core.llm import client
from core.config import MODEL_NAME
from core.prompts import QUERY_CLASSIFICATION_PROMPT

def classify_query(query_text:str):
    response=client.models.generate_content(
        model=MODEL_NAME,
        contents=QUERY_CLASSIFICATION_PROMPT.format(query=query_text)
    )
    return response.text