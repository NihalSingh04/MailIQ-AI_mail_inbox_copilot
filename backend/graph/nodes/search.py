from graph.state import GraphState

from agents.search_agent import search_email


def search_node(state: GraphState) -> GraphState:
    print("Running Search node")
    state.response = search_email(
        state.query,
        state.context,
    )

    return state