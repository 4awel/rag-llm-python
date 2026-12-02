from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.routes import chat

app = FastAPI(title="LLM SERVER")

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origin.split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api")

@app.get("/health")
def health_check():
    return {"status": "ok"}