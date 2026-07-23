from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

    def chunk_documents(self, documents):
        return self.splitter.split_documents(documents)

    def split(self, text):
        return self.splitter.split_text(text)