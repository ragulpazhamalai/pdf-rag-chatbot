from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from config import *
from prompts import QA_PROMPT

def format_docs(docs):
    return "\n\n".join(
        doc.page_content
        for doc in docs
    )

embedding = OpenAIEmbeddings(
    model=EMBEDDING_MODEL
)

vector_store = Chroma(
    persist_directory=CHROMA_DB,
    embedding_function=embedding,
)

retriever = vector_store.as_retriever(
    search_kwargs={
        "k": TOP_K
    }
)

llm = ChatOpenAI(
    model=LLM_MODEL,
    temperature=TEMPERATURE,
)

chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough(),
    }
    | QA_PROMPT
    | llm
    | StrOutputParser()
)

def ask_question(question: str):

    return chain.invoke(question)