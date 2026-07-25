class Retriever:

    def __init__(self, vectorstore):
        self.vectorstore = vectorstore
        self.retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )

    def get_retriever(self):
        return self.retriever

    def search(self, query):
        return self.retriever.invoke(query)