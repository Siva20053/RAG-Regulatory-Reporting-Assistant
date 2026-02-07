from langchain_community.document_loaders import PyPDFLoader

def load_documents(file_path="data/corep template.pdf"):
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents
