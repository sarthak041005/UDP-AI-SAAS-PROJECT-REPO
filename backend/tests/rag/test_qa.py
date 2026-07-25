from app.rag.llm.gemini import GeminiLLM
from app.rag.chains.qa_chain import QAChain
from app.rag.pipelines.rag_pipeline import RAGPipeline

pipeline = RAGPipeline()

retriever = pipeline.ingest(
    r"uploads\Week_5_Project (2).pdf"
)

llm = GeminiLLM().get_llm()

qa = QAChain(llm, retriever)

answer = qa.ask("Summarize this document.")

print(answer)