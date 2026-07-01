from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

#loading pdf files 
load_dotenv()
loader = PyPDFLoader("data/ML_cheatsheets.pdf")
docs = loader.load()
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")
llm = ChatOpenAI(model="gpt-4o-mini",temperature=0)

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(docs)
vector_store = Chroma.from_documents(
        documents = chunks,
        embedding = embedding_model,
        persist_directory = "chroma_db")
print("Vector store created successfully!")

question = input("Ask your question: ")

# results = vector_store.similarity_search(
#    "What is PCA?",k=3)
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

results = retriever.invoke(question)

def format_docs(docs):
    return "\n\n".join([doc.page_content for doc in results])

context = format_docs(results)

prompt = ChatPromptTemplate.from_template(
    """
    You are an AI Assistant. answer only from the given context.

    Context: {context}

    Question: {question} """
)

formatted_prompt = prompt.invoke(
    {
        "context": context,
        "question": question
    }
)
# context = "\n\n".join([doc.page_content for doc in results])

# prompt = f"""
# Youu are an AI Assistant. answer only from the given context.

# Context: {context}

# Question: {question} """

Chain = (
{
    "context": retriever  | format_docs,
    "question":  RunnablePassthrough(),
} |prompt | llm | StrOutputParser())

answer = Chain.invoke(question)
print(answer)
# response = llm.invoke(formatted_prompt)
# print(response.content)