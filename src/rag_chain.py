from src.prompt import SYSTEM_PROMPT
from langchain_core.messages import SystemMessage , HumanMessage

def ask_question(llm, retriever, question):
    docs = retriever.invoke(question)

    context = "\n\n".join([d.page_content for d in docs])

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"""Context:{context} Question:{question}""")]

    response = llm.invoke(messages)

    return response.content, docs