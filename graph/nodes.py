# nodes.py
def rewrite_query(state):
    """Rewrite the query (simple cleaning for now)"""

    query = state["querry"]

    refined_query = query.strip().lower()

    return {
        "querry": refined_query
    }


def retrieve_documents(state):
    """Simulate retrieving documents from a vector store"""

    query = state["querry"]

    # Dummy documents (replace later with vector DB retrieval)
    docs = [
        "LangGraph is a framework for building stateful AI workflows.",
        "LangChain provides tools for building LLM applications."
    ]

    return {
        "documents": docs
    }


def grade_documents(state):
    """Filter documents for relevance"""

    docs = state["documents"]

    filtered_docs = []

    for doc in docs:
        if "langgraph" in doc.lower():
            filtered_docs.append(doc)

    need_web_search = len(filtered_docs) == 0

    return {
        "filtered_documents": filtered_docs,
        "need_web_search": need_web_search
    }


def web_search(state):
    """Fallback web search if no relevant docs found"""

    query = state["querry"]

    # Dummy web search results
    results = [
        "LangGraph is a library used to create graph-based workflows for LLM applications.",
        "It enables building complex AI agents using nodes and edges."
    ]

    return {
        "web_results": results
    }


def generate_answer(state):
    """Generate final response"""

    docs = state["filtered_documents"]

    if len(docs) == 0:
        docs = state["web_results"]

    answer = " ".join(docs)

    return {
        "generation": answer
    }