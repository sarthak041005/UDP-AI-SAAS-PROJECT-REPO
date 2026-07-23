from app.rag.loaders.pdf_loader import PDFLoader
from app.rag.preprocess.text_cleaner import TextCleaner
from app.rag.chunking.text_chunker import TextChunker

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

print("=" * 50)
print(f"Total Chunks: {len(chunks)}")
print("=" * 50)

print("\nFIRST CHUNK:\n")
print(chunks[0].page_content)

print("\n" + "=" * 50)

print("LAST CHUNK:\n")
print(chunks[-1].page_content)