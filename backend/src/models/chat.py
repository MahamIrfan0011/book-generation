from typing import List, Optional
from pydantic import BaseModel

class ChatQuery(BaseModel):
    """
    Represents a user's question to the RAG chatbot.
    """
    query: str
    context: Optional[str] = None

class ChatResponse(BaseModel):
    """
    Represents the RAG chatbot's answer.
    """
    answer: str
    sources: List[str]
