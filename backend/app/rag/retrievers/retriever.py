class Retriever:

    def __init__(self, vectorstore):

        self.vectorstore = vectorstore

    def retrieve(self, query, k=4):

        docs = self.vectorstore.similarity_search(query, k=k)

        return docs