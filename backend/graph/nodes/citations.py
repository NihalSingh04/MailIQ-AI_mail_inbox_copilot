from graph.state import GraphState


def citation_node(
    state: GraphState,
) -> GraphState:

    print("Running Citation Node")
    print("Before:", len(state.messages))

    citations = []

    seen = set()

    for chunk in state.retrieved_chunks:

        metadata = chunk["metadata"]

        email_id = metadata["email_id"]

        if email_id in seen:
            continue

        seen.add(email_id)

        citations.append(
            {
                "chunk_id":chunk["chunk_id"],
                "email_id": email_id,
                "subject": metadata["subject"],
                "sender": metadata["sender"],
                "date": metadata["date"],
            }
        )
    
    print("After:", len(state.messages))

    state.citations = citations

    return state