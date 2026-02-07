import streamlit as st

from src.vector_store import load_vector_store
from src.retriever import get_retriever
from src.llm_model import get_llm
from src.rag_chain import ask_question
from src.json_parser import clean_json
from src.validator import validate_response


st.set_page_config(page_title="Regulatory AI Assistant")

st.title("LLM-Powered Regulatory Reporting Assistant")

st.write("Ask questions about COREP regulatory templates.")


@st.cache_resource
def initialize_system():
    vs = load_vector_store()
    retriever = get_retriever(vs)
    llm = get_llm()
    return retriever, llm


retriever, llm = initialize_system()


question = st.text_input("Enter your question:")

if st.button("Run Analysis"):

    if question:

        with st.spinner("Analyzing regulatory documents..."):

            response, sources = ask_question(
                llm,
                retriever,
                question
            )

            parsed = clean_json(response)

            validation = validate_response(parsed)

        st.subheader("Structured Output")
        st.json(parsed)

        st.subheader("Validation")
        st.write(validation)

        st.subheader("Audit Trail")

        for i, doc in enumerate(sources):
            with st.expander(f"Source {i+1}"):
                st.write(doc.page_content[:800])
