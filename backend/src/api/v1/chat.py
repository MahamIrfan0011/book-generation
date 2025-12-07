from fastapi import APIRouter, HTTPException
from backend.src.models.chat import ChatQuery, ChatResponse
from backend.src.services.rag import RAGService

router = APIRouter()
rag_service = RAGService()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(query: ChatQuery):
    """
    Handles chat queries to the RAG chatbot.
    """
    try:
        context_filter = None
        if query.context:
            # For now, if context is provided, assume it's a direct reference
            # and search within that context.
            # A more sophisticated approach might embed the context as part of the query
            # or use it to filter search results.
            # As per our spec, query.context is text selected from the frontend.
            # We'll need a way to map this text back to specific document IDs or chunks
            # if we want to filter Qdrant search.
            # For now, let's just treat it as an additional part of the query
            # for retrieval.
            full_query_text = f"{query.context}\nQuestion: {query.query}"
        else:
            full_query_text = query.query

        # Retrieve relevant context from Qdrant
        retrieved_contexts = await rag_service.retrieve_context(full_query_text)
        
        # Generate answer using the retrieved contexts
        answer = await rag_service.generate_answer(query.query, retrieved_contexts)
        
        # Extract sources from retrieved contexts if possible (e.g., from payload)
        # For now, just return a generic source placeholder or the context itself.
        # In a real impl, retrieve_context would return objects with sources.
        sources = ["Retrieved from textbook content"] if retrieved_contexts else []

        return ChatResponse(answer=answer, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
