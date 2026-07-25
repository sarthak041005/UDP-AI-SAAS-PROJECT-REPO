from app.rag.loaders.pdf_loader import PDFLoader
from app.rag.preprocess.text_cleaner import TextCleaner
from app.rag.chunking.text_chunker import TextChunker
from app.rag.embeddings.embedder import Embedder
from app.rag.vectorstores.chroma_store import ChromaStore

# Load PDF
loader = PDFLoader(r"uploads\Week_5_Project (2).pdf")
docs = loader.load()

# Clean
cleaner = TextCleaner()
for doc in docs:
    doc.page_content = cleaner.clean(doc.page_content)

# Chunk
chunker = TextChunker()
chunks = chunker.chunk_documents(docs)

# Create embeddings
embedder = Embedder()

# Store in Chroma
store = ChromaStore(embedder.embedding)
vectorstore = store.create_vectorstore(chunks)

query = "What is this document about?"

print("=" * 60)
print("Similarity Search")
print("=" * 60)

results = vectorstore.similarity_search(query, k=3)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 60)
    print(doc.page_content)