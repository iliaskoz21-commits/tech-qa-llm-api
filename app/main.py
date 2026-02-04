from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Tech QA LLM API",
    description="FastAPI API for answering technical questions using local LLMs (Mistral/Ollama).",
    version="1.0.0"
)

# Include the API router
app.include_router(router, prefix="/api")
