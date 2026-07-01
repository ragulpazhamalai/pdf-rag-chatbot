from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings

from config import *

loader = PyPDFLoader(PDF_PATH)
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)

chunks = splitter.split_documents(docs)

embedding = OpenAIEmbeddings(
    model=EMBEDDING_MODEL
)

Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory=CHROMA_DB,
)

print("✅ Chroma database created!")