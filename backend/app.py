from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.upload import router

app = FastAPI(
    title="Tick-It AI Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Tick-It AI Backend Running"
    }

@app.get("/health")
def health():
    return {
        "status": "OK"
    }

app.include_router(router)