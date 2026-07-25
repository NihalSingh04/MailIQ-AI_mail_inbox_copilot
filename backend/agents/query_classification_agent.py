from core.groq_llm import groq_client
from core.config import GROQ_MODEL_NAME
from core.prompts import QUERY_CLASSIFICATION_PROMPT
from services.cleaner import clean_llm_response
def classify_query(query_text:str):

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[{
            "role":"user",
            "content":QUERY_CLASSIFICATION_PROMPT.format(query=query_text)
        }],
        temperature=0,
        
    )
    print(f"<><>query classification node executed<>")
    # return response.choices[0].message.content
    answer = clean_llm_response(
        response.choices[0].message.content
    )
    return answer