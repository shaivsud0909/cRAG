from logsy.logger import setup_logger
from models.schema import ChatRequest
from graph.workflow import app

logger=setup_logger()

def chat(query: ChatRequest):
    state = {
        "querry": query,
        "documents": [],
        "filtered_documents": [],
        "need_web_search": False,
        "web_results": [],
        "generation": ""
    }
    logger.info(f"Received query: {query} and initial state: {state}")
    result = app.invoke(state)

    return {"response": result["generation"]}

