from graph.state import GraphState


def route_query(state: GraphState):

    routes = {
        "INTERNSHIP": "internship",
        "JOB": "job",
        "MEETING": "meeting",
        "TASK": "task",
        "SUMMARY": "summary",
        "GENERAL": "search",
    }

    return routes.get(
        state.classification,
        "search",
    )