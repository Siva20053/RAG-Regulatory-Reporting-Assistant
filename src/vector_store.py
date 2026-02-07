from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
import os

load_dotenv()

DB_PATH = "faiss_index"


def create_vector_store(chunks):
    """
    Run this ONLY ONCE to create the FAISS index.
    """

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_store.save_local(DB_PATH)

    print("FAISS index created and saved!")

    return vector_store


def load_vector_store():
    """
    Load FAISS instantly instead of recomputing embeddings.
    """

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    vector_store = FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store
