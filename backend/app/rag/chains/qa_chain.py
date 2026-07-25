class QAChain:

    def __init__(self, llm, retriever):
        self.llm = llm
        self.retriever = retriever

    def ask(self, question):

        docs = self.retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = f"""
You are an AI assistant.

Answer the question ONLY using the context below.

Context:
{context}

Question:
{question}

If the answer is not present in the context, say:
"I couldn't find that information in the uploaded document."
"""

        response = self.llm.invoke(prompt)

        return response.content