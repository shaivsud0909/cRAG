from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated
from nodes import rewrite_query, retrieve_documents, grade_documents, web_search, generate_answer



class cRAG(TypedDict):
    querry:str
    documents:list
    filtered_documents:list
    need_web_search:bool
    web_results:list
    generation:str


graph = StateGraph(cRAG)


# Add nodes
graph.add_node("rewrite_query", rewrite_query)
graph.add_node("retrieve_documents", retrieve_documents)
graph.add_node("grade_documents", grade_documents)
graph.add_node("web_search", web_search)
graph.add_node("generate_answer", generate_answer)

# Edges
graph.add_edge(START, "rewrite_query")
graph.add_edge("rewrite_query", "retrieve_documents")
graph.add_edge("retrieve_documents", "grade_documents")

# Conditional routing
def route_decision(state: cRAG):
    if state["need_web_search"]:
        return "web_search"
    return "generate_answer"


graph.add_conditional_edges(
    "grade_documents",
    route_decision,
    {
        "web_search": "web_search",
        "generate_answer": "generate_answer",
    },
)

graph.add_edge("web_search", "generate_answer")
graph.add_edge("generate_answer", END)

# Compile graph
app = graph.compile()


#display graph
from IPython.display import Image, display
display(Image(app.get_graph().draw_mermaid_png()))

png_data = app.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(png_data)
print("Saved to graph.png")