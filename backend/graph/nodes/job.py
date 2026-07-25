from graph.state import GraphState

from agents.job_agent import analyze_job_emails


def job_node(state: GraphState) -> GraphState:
    print("Running Job node")
    state.response = analyze_job_emails(
        state.query,
        state.context,
    )

    return state