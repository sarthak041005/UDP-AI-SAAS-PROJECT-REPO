from app.rag.pipelines.rag_pipeline import RAGPipeline
from app.rag.retrievers.retriever import Retriever
from app.rag.vectorstores.chroma_store import ChromaStore

pipeline = RAGPipeline()

retriever = pipeline.ingest(
    r"uploads\Week_5_Project (2).pdf"
)

docs = retriever.invoke("What is this project about?")

print("=" * 50)

for i, doc in enumerate(docs, 1):
    print(f"Result {i}")
    print(doc.page_content[:500])
    print("-" * 50)