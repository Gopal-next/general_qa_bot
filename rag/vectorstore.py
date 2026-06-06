## Vector db

from langchain_community.vectorstores import Chroma
from rag.embeddings import get_embeddings

def vector_database(chunks):
    embedding_model = get_embeddings()
    
    vectordb = Chroma.from_documents(
        documents=chunks, 
        embedding=embedding_model
    )
    return vectordb