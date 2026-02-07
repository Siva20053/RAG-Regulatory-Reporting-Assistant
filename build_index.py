from src.loader import load_documents
from src.chunker import chunk_documents
from src.vector_store import create_vector_store

PDF_PATH = "data/corep template.pdf"

print("Loading documents...")
docs = load_documents(PDF_PATH)

print("Chunking documents...")
chunks = chunk_documents(docs)

print(f"Total chunks: {len(chunks)}")

print("Creating FAISS index...")
create_vector_store(chunks)

print(" DONE EMBEDDINGS.")
