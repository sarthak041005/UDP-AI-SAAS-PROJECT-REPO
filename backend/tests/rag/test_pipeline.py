from app.rag.pipelines.rag_pipeline import RAGPipeline

pipeline = RAGPipeline()

retriever = pipeline.ingest_pdf(
    r"uploads\Week_5_Project (2).pdf"
)

results = retriever.invoke("What is this document about?")

for doc in results:
    print(doc.page_content)