from langchain.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="mistral")

qa_prompt = ChatPromptTemplate.from_template("""
Answer the question based on the following website content.

Content:
{context}

Question:
{question}
""")

qa_chain = qa_prompt | llm

def answer_question(intent: str, question: str) -> str:
    with open(f"data/{intent}.txt", encoding="utf-8") as f:
        content = f.read()
    
    return qa_chain.invoke({"context": content, "question": question}).content
