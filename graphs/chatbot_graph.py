from langgraph.graph import StateGraph
from langchain_core.runnables import RunnableLambda
from pipeline.intent import detect_intent
from pipeline.answerer import answer_question
import logging

logger = logging.getLogger(__name__)

def intent_node(state):
    query = state["query"]
    intent = detect_intent(query)
    logger.info(f"Intent: {intent}")
    logger.info(f"Query: {query}")
    return {
        "intent": intent,
        "query": query
    }

def answer_node(state):
    answer = answer_question(state["intent"], state["query"])
    return {"answer": answer}

def build_graph():
    graph = StateGraph(dict)
    graph.add_node("intent", RunnableLambda(intent_node))
    graph.set_entry_point("intent")
    logger.info("Intent node added: intent")
    graph.add_node("answer", RunnableLambda(answer_node))
    graph.add_edge("intent", "answer")
    graph.set_finish_point("answer")
    return graph.compile()
