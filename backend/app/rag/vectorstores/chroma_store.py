from langchain_community.vectorstores import Chroma


class ChromaStore:

    def __init__(self, embedding):
        self.embedding = embedding

    def create_vectorstore(self, documents):

        vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding,
            persist_directory="data/indexes"
        )

        return vectorstore