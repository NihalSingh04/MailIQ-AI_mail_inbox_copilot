from graph.state import GraphState

from agents.internship_agent import analyze_internship_emails


def internship_node(state: GraphState) -> GraphState:
    print("Running Internship node")
    state.response = analyze_internship_emails(
        state.query,
        state.context,
    )

    return state