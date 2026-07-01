from langchain_core.prompts import ChatPromptTemplate

QA_PROMPT = ChatPromptTemplate.from_template(
    """
You are an AI assistant.

Answer ONLY from the provided context.

If the answer is not found in the context, say:

"I couldn't find that information in the document."

Context:
{context}

Question:
{question}
"""
)