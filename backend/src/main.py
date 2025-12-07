from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import sys
from loguru import logger

# Configure Loguru
logger.remove() # Remove default handler
logger.add(sys.stderr, level="INFO", colorize=True, format="{level.icon} <green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>")

app = FastAPI(
    title="AI Textbook RAG API",
    description="API for the AI-Native Textbook's Retrieval-Augmented Generation (RAG) chatbot.",
    version="1.0.0",
)

# CORS middleware to allow frontend to communicate with backend
# In a production environment, restrict to specific origins.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
async def read_root():
    logger.info("Root endpoint accessed.")
    return {"message": "Welcome to the AI Textbook RAG API!"}

# Register API routers here
from backend.src.api.v1.chat import router as chat_router
app.include_router(chat_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    # Example environment variable setup for local testing
    os.environ["SENTENCE_TRANSFORMER_MODEL"] = "all-MiniLM-L6-v2"
    
    logger.info("Starting FastAPI application with Uvicorn.")
    uvicorn.run(app, host="0.0.0.0", port=8000)
