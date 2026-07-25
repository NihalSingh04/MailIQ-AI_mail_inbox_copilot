from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from graph.state import GraphState
from services.generate_context import generate_email_context

MAX_HISTORY_MESSAGES = 4
MAX_RETRIEVED_CHUNKS = 3


def context_node(state: GraphState):


    print("Running Context Node")
    print("Before:", len(state.messages))

    # Keep only the most recent conversation history
    recent_messages = state.messages[-MAX_HISTORY_MESSAGES:]

    history = []

    for message in recent_messages:

        if isinstance(message, HumanMessage):
            role = "USER"

        elif isinstance(message, AIMessage):
            role = "ASSISTANT"

        elif isinstance(message, SystemMessage):
            role = "SYSTEM"

        else:
            role = "UNKNOWN"

        history.append(f"{role}: {message.content}")

    conversation_history = "\n".join(history)

    # Keep only the top retrieved chunks
    retrieved_chunks = state.retrieved_chunks[:MAX_RETRIEVED_CHUNKS]

    email_context = generate_email_context(retrieved_chunks)

    print(f"Conversation History Length : {len(conversation_history)}")
    print(f"Email Context Length        : {len(email_context)}")
    print(f"Total Context Length        : {len(conversation_history) + len(email_context)}")

    print("After:", len(state.messages))
    return {
        "context": f"""
Conversation History:
{conversation_history}

----------------------------------------

Retrieved Email Context:
{email_context}
"""
    }