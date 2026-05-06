from rag.vector_store import vector_store


def retrieve_context(query: str) -> str:
    """
    Retrieve relevant context for the given query from vector store.
    Currently returns top matching chunk.
    """
    context = vector_store.search(query)

    if not context:
        return "No relevant context found."

    return context