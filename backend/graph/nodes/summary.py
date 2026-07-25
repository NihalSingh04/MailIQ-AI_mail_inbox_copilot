from graph.state import GraphState

from agents.summary_agent import summarize_email


def summary_node(state: GraphState) -> GraphState:
    print("Running Summary node")
    state.response = summarize_email(
        state.query,
        state.context,
    )

    return state