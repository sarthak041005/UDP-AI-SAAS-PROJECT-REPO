from app.rag.loaders.pdf_loader import PDFLoader
from app.rag.preprocess.text_cleaner import TextCleaner
from app.rag.chunking.text_chunker import TextChunker
from app.rag.embeddings.embedder import Embedder
from app.rag.vectorstores.chroma_store import ChromaStore

# Load PDF
loader = PDFLoader(r"uploads\Week_5_Project (2).pdf")
docs = loader.load()

# Clean text
cleaner = TextCleaner()
for doc in docs:
    doc.page_content = cleaner.clean(doc.page_content)

# Chunk documents
chunker = TextChunker()
chunks = chunker.chunk_documents(docs)

# Create embeddings
embedder = Embedder()

# Create vector database
store = ChromaStore(embedder.embedding)
vectorstore = store.create_vectorstore(chunks)

print("=" * 50)
print("Vector database created successfully!")
print("=" * 50)