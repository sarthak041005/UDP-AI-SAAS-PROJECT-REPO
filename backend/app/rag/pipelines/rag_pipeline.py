from app.rag.loaders.pdf_loader import PDFLoader
from app.rag.preprocess.text_cleaner import TextCleaner
from app.rag.chunking.text_chunker import TextChunker
from app.rag.embeddings.embedder import Embedder
from app.rag.vectorstores.chroma_store import ChromaStore
from app.rag.retrievers.retriever import Retriever


class RAGPipeline:

    def __init__(self):
        self.cleaner = TextCleaner()
        self.chunker = TextChunker()
        self.embedder = Embedder()

    def ingest(self, pdf_path):

        loader = PDFLoader(pdf_path)
        docs = loader.load()

        for doc in docs:
            doc.page_content = self.cleaner.clean(doc.page_content)

        chunks = self.chunker.chunk_documents(docs)

        store = ChromaStore(self.embedder.embedding)
        vectorstore = store.create_vectorstore(chunks)

        return Retriever(vectorstore).get_retriever()