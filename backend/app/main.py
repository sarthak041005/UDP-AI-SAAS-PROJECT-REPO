from fastapi import FastAPI

app = FastAPI(title="Backend RAG API")


@app.get("/")
def root():
    return {
        "message": "Backend RAG API is running!"
    }