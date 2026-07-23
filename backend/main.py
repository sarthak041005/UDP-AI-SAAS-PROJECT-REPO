from fastapi import FastAPI
from app.api.routes.rag import router

app = FastAPI(title="Backend RAG API")

app.include_router(router, prefix="/rag", tags=["RAG"])