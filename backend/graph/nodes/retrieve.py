from graph.state import GraphState
from rag.retriever import search_chunks


def retrieve_node(state: GraphState) -> GraphState:

    print("Running Retrieve Node...")

    state.retrieved_chunks = search_chunks(
        query=state.query,
        collection_name=state.collection_name,
        category=state.classification,
    )

    return state