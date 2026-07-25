from graph.state import GraphState

from agents.task_agent import analyze_task_emails


def task_node(state: GraphState) -> GraphState:
    print("Running Task node")
    state.response = analyze_task_emails(
        state.query,
        state.context,
    )

    return state