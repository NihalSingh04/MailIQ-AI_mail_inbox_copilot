from langchain_core.messages import AIMessage

from graph.state import GraphState
from core.groq_llm import groq_client
from core.config import GROQ_MODEL_NAME
from services.cleaner import clean_llm_response


SYSTEM_PROMPT = """
You are the final response generator for an AI Email Copilot.

You are given outputs from one or more specialist agents.

Your job is to merge them into ONE final answer.

Rules:
- Do not mention agents.
- Remove duplicate information.
- Keep only information relevant to the user's query.
- If two agents mention the same thing, combine them naturally.
- Produce a clean, conversational response.
- Use markdown when appropriate.
- Never invent information.
"""


def response_generator_node(state: GraphState) -> GraphState:

    print("Running Response Generator Node")
    print("Before:", len(state.messages))
    if not state.agent_outputs:
        return {
            "response": "I couldn't find any relevant information.",
            "messages": [
                AIMessage(
                    content="I couldn't find any relevant information."
                )
            ]
        }

    combined_outputs = ""

    for agent_name, output in state.agent_outputs.items():
        combined_outputs += f"\n\n### {agent_name.upper()} AGENT\n{output}"

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": f"""
    print("After:", len(state.messages))
User Query:
{state.query}

Agent Outputs:
{combined_outputs}

Generate the final response.
""",
            },
        ],
    )

    final_response = clean_llm_response(response.choices[0].message.content.strip())

    return {
        "response": final_response,
        "messages": [
            AIMessage(content=final_response)
        ]
    }