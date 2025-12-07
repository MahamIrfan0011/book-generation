from typing import List
from qdrant_client.models import PointStruct, Filter, FieldCondition, MatchValue
from backend.src.core.qdrant import get_qdrant_client
from backend.src.core.embedder import Embedder
from backend.src.services.indexing import COLLECTION_NAME

class RAGService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self.embedder = Embedder()
        # Ensure collection exists (handled by IndexingService init)
        # self._initialize_collection() # No need to re-initialize here

    async def retrieve_context(self, query: str, context_filter: dict = None, top_k: int = 5) -> List[str]:
        """
        Retrieves relevant document chunks from Qdrant based on the query.
        """
        query_embedding = self.embedder.embed_query(query)

        qdrant_filter = None
        if context_filter:
            # Example: Filter by document_id if context_filter = {"document_id": "chapter_1"}
            qdrant_filter = Filter(
                must=[
                    FieldCondition(
                        key=k,
                        match=MatchValue(value=v)
                    ) for k, v in context_filter.items()
                ]
            )

        search_result = self.qdrant_client.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_embedding,
            query_filter=qdrant_filter,
            limit=top_k,
            with_payload=True,
        )

        contexts = [hit.payload['content'] for hit in search_result if hit.payload and 'content' in hit.payload]
        return contexts

    async def generate_answer(self, query: str, context: List[str]) -> str:
        """
        Generates an answer using a hypothetical Language Model based on the query and retrieved context.
        This is a placeholder and would integrate with an actual LLM (e.g., Gemini, OpenAI).
        """
        if not context:
            return "I couldn't find relevant information in the textbook to answer your question."
        
        # Simple placeholder for LLM integration
        # In a real application, you would pass context and query to an LLM
        # For example:
        # llm_response = await call_llm_api(prompt=f"Context: {' '.join(context)}\nQuestion: {query}\nAnswer:")
        
        # For now, just summarize the context or indicate what was found
        combined_context = "\n".join(context)
        answer_prefix = "Based on the textbook, I found the following information: "
        
        # Simulate a simple summarization or direct use of context
        if len(combined_context) > 200: # Simple heuristic
             return f"{answer_prefix}{combined_context[:200]}..."
        else:
             return f"{answer_prefix}{combined_context}"


# Example usage (for testing this module)
if __name__ == "__main__":
    import asyncio
    import os

    async def main():
        # Ensure environment variables are set for embedder and qdrant client
        os.environ["SENTENCE_TRANSFORMER_MODEL"] = "all-MiniLM-L6-v2"
        # Assuming Qdrant is running locally or QDRANT_HOST is set

        rag_service = RAGService()

        # You might need to run the indexing script first to populate Qdrant
        print("Please ensure Qdrant is populated with data before running this example.")
        print("Example: python backend/src/scripts/ingest.py")

        query = "What are the basics of humanoid robotics?"
        print(f"\nQuery: {query}")
        context = await rag_service.retrieve_context(query)
        print(f"Retrieved Context: {context}")
        answer = await rag_service.generate_answer(query, context)
        print(f"Generated Answer: {answer}")

        # Example with context filter (if applicable, e.g., for specific chapter)
        # filtered_query = "What is ROS 2?"
        # chapter_filter = {"document_id": "03-ros2-fundamentals"}
        # print(f"\nQuery (filtered): {filtered_query} in chapter 03")
        # filtered_context = await rag_service.retrieve_context(filtered_query, context_filter=chapter_filter)
        # print(f"Retrieved Filtered Context: {filtered_context}")
        # filtered_answer = await rag_service.generate_answer(filtered_query, filtered_context)
        # print(f"Generated Filtered Answer: {filtered_answer}")

    asyncio.run(main())
