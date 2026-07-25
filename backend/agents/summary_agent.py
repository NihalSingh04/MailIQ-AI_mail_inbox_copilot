from core.config import GROQ_MODEL_NAME
from core.groq_llm import groq_client
from core.prompts import SUMMARY_PROMPT
from services.cleaner import clean_llm_response

def summarize_email(
    query: str,
    context: str,
) -> str:

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[{
            "role":"user",
            "content":SUMMARY_PROMPT.format(query=query, context=context)
        }],
        temperature=0,
        
    )
    answer = clean_llm_response(
        response.choices[0].message.content
    )
    return answer