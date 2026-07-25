from langchain.prompts import PromptTemplate

template = """
You are an AI assistant.

Use the context below to answer the user's question.

Context:
{context}

Question:
{question}

If the answer is not present in the context, reply:
"I couldn't find that information in the uploaded document."

Answer:
"""

PROMPT = PromptTemplate(
    template=template,
    input_variables=["context", "question"]
)