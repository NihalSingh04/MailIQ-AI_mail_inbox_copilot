from langchain_core.messages import HumanMessage

from core.sessions import MailIQSession
from graph.builder import mailiq_graph
from graph.state import GraphState


def process_query(
    query: str,
    session: MailIQSession,
):
    """
    Entry point to the MailIQ workflow.
    Builds the initial GraphState and invokes the LangGraph workflow.
    """

    print("Executing MailIQ Orchestrator...")

    state = GraphState(
        query=query,
        collection_name=session.collection_name,
        chat_history=session.chat_history,
        messages=[
            HumanMessage(content=query)
        ],
    )

    result = mailiq_graph.invoke(
        state,
        config={
            "configurable": {
                "thread_id": session.collection_name
            }
        },
    )

    return result