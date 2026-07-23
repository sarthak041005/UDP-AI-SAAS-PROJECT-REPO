from fastapi import APIRouter, UploadFile, File, Form
import shutil
import os

from app.services.rag_service import RAGService

router = APIRouter()

rag = RAGService()

vectorstore = None


@router.post("/upload")

async def upload_pdf(file: UploadFile = File(...)):

    global vectorstore

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    vectorstore = rag.ingest_pdf(file_path)

    return {"message": "PDF uploaded successfully"}


@router.post("/ask")

async def ask(question: str = Form(...)):

    global vectorstore

    if vectorstore is None:
        return {"error": "Upload a PDF first"}

    answer = rag.ask_question(vectorstore, question)

    return {
        "question": question,
        "answer": answer
    }