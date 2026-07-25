from graph.state import GraphState

from agents.meeting_agent import analyze_meeting_emails


def meeting_node(state: GraphState) -> GraphState:
    print("Running Meeting node")
    state.response = analyze_meeting_emails(
        state.query,
        state.context,
    )

    return state