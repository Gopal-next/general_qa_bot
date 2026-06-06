## Document loader

from langchain_community.document_loaders import PyPDFLoader

def document_loader(file_path):
    loader = PyPDFLoader(file_path)
    loaded_document = loader.load()
    return loaded_document
