from langchain.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import logging
logger = logging.getLogger(__name__)
llm = ChatOllama(model="mistral")

intent_prompt = ChatPromptTemplate.from_template("""
Classify the user's query into one of these two intents: "company" or "job".
Respond with ONLY the intent word — no explanation.

Query: {query}
Intent:
""")

intent_chain = intent_prompt | llm

def detect_intent(query: str) -> str:
    result = intent_chain.invoke({"query": query}).content
    logger.info(f"Raw LLM intent output: {result}")
    return result.strip().lower()
