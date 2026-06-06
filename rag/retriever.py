import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains  import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from rag.loader import document_loader
from rag.splitter import text_splitter
from rag.vectorstore import vector_database
from dotenv import load_dotenv

load_dotenv()

def retriever_qa(file, query):
    splits = document_loader(file)
    chunks = text_splitter(splits)
    vectordb = vector_database(chunks)
    retriever_obj = vectordb.as_retriever()
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )
    
    system_prompt = (
        "Use the given pieces of context to answer the question. "
        "If you don't know the answer, say that you don't know.\n\n"
        "Context:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever_obj, question_answer_chain)
    
    response = rag_chain.invoke({"input": query})
    return response["answer"]