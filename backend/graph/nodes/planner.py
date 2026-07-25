from graph.state import GraphState

from agents.planner_agent import plan


def planner_node(
    state: GraphState,
) -> GraphState:

    print("Running Planner Node")

    state.selected_agents = plan(
        query=state.query,
        context=state.context,
    )

    return state