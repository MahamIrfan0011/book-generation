from typing import List
from qdrant_client.models import Distance, VectorParams
from backend.src.core.qdrant import get_qdrant_client
from backend.src.core.embedder import Embedder

COLLECTION_NAME = "textbook_chapters"

class IndexingService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self.embedder = Embedder()
        self._initialize_collection()

    def _initialize_collection(self):
        """
        Ensures the Qdrant collection exists and has the correct configuration.
        """
        # Get embedding dimension from a dummy embedding
        dummy_embedding = self.embedder.embed_query("test")
        vector_size = len(dummy_embedding)

        if not self.qdrant_client.collection_exists(collection_name=COLLECTION_NAME):
            self.qdrant_client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
            )
            print(f"Qdrant collection '{COLLECTION_NAME}' created.")
        else:
            print(f"Qdrant collection '{COLLECTION_NAME}' already exists.")

    def chunk_text(self, text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> List[str]:
        """
        Splits text into smaller chunks. This is a simple splitting strategy.
        More advanced strategies (e.g., recursive character text splitter) might be used.
        """
        # A very basic chunking for demonstration.
        # In a real application, you'd use a library like Langchain's text splitter.
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - chunk_overlap):
            chunk = " ".join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        return chunks

    def index_document(self, document_id: str, content: str, metadata: dict):
        """
        Chunks a document, embeds the chunks, and stores them in Qdrant.
        """
        chunks = self.chunk_text(content)
        embeddings = self.embedder.embed_documents(chunks)

        points = []
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            payload = {
                "document_id": document_id,
                "chunk_id": i,
                "content": chunk,
                **metadata
            }
            points.append({
                "id": f"{document_id}-{i}", # Unique ID for each chunk
                "vector": embedding,
                "payload": payload
            })
        
        # Upsert points to Qdrant
        self.qdrant_client.upsert(
            collection_name=COLLECTION_NAME,
            wait=True,
            points=points
        )
        print(f"Indexed {len(chunks)} chunks for document '{document_id}' into Qdrant.")

if __name__ == "__main__":
    # This example requires QDRANT_HOST and optionally QDRANT_API_KEY to be set
    # Or, if QDRANT_HOST is not set, it will use an in-memory client.

    # Dummy environment variables for local in-memory Qdrant
    os.environ["SENTENCE_TRANSFORMER_MODEL"] = "all-MiniLM-L6-v2"
    
    indexer = IndexingService()

    # Example document
    doc_id = "test_chapter_1"
    doc_content = "This is the content of the first test chapter. It talks about various topics related to Physical AI and Robotics. We will split this text into multiple smaller chunks to be indexed. Each chunk will have an embedding and associated metadata. This process is crucial for the Retrieval-Augmented Generation system to work effectively."
    doc_metadata = {"title": "Test Chapter One", "author": "AI Agent"}

    indexer.index_document(doc_id, doc_content, doc_metadata)
    
    # You can now query Qdrant to verify
    print("\n--- Verifying index ---")
    search_result = indexer.qdrant_client.search(
        collection_name=COLLECTION_NAME,
        query_vector=indexer.embedder.embed_query("Physical AI topics"),
        limit=2
    )
    for hit in search_result:
        print(f"Hit: {hit.payload['content']} (Score: {hit.score})")
