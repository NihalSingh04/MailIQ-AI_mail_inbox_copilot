from core.config import GROQ_MODEL_NAME
from core.groq_llm import groq_client
from core.prompts import TASK_PROMPT
from services.cleaner import clean_llm_response

def analyze_task_emails(
    query: str,
    context: str,
) -> str:

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[{
            "role":"user",
            "content":TASK_PROMPT.format(query=query, context=context)
        }],
        temperature=0,
        
    )
    # print(response.choices[0].message.content)
    # return response.choices[0].message.content

    answer = clean_llm_response(
        response.choices[0].message.content
    )
    return answer