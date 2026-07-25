from google.genai.errors import ClientError

from core.config import MODEL_NAME
from core.llm import client


def generate(
    prompt: str,
    model: str = MODEL_NAME,
) -> str:
    """
    Centralized LLM Router.

    Currently:
        Gemini

    Future:
        Gemini
        ↓
        Groq
        ↓
        OpenAI
        ↓
        Claude
    """

    try:

        response = client.models.generate_content(
            model=model,
            contents=prompt,
        )

        return response.text

    except ClientError as e:

        print(f"[Gemini Error] {e}")

        raise e