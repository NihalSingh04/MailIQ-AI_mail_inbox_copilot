from graph.state import GraphState

from agents.query_classification_agent import classify_query


def classify_node(state: GraphState) -> GraphState:
    print("Running classification node")
    print("Before:", len(state.messages))
    state.classification = classify_query(
        state.query
    ).strip().upper()
    print("After:", len(state.messages))

    return state