from app.rag.embeddings.embedder import Embedder

texts = [
    "Artificial Intelligence is transforming healthcare.",
    "Machine learning is a subset of AI.",
    "Python is widely used for data science."
]

embedder = Embedder()

embeddings = embedder.embed_documents(texts)

print(f"Number of embeddings: {len(embeddings)}")
print(f"Embedding dimension: {len(embeddings[0])}")