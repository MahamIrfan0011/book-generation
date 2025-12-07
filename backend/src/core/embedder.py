import os
from sentence_transformers import SentenceTransformer

class Embedder:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Embedder, cls).__new__(cls)
            model_name = os.getenv("SENTENCE_TRANSFORMER_MODEL", "all-MiniLM-L6-v2")
            print(f"Loading Sentence Transformer model: {model_name}")
            cls._instance.model = SentenceTransformer(model_name)
        return cls._instance

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """
        Embeds a list of documents (texts) into vectors.
        """
        embeddings = self.model.encode(texts, convert_to_tensor=False).tolist()
        return embeddings

    def embed_query(self, text: str) -> list[float]:
        """
        Embeds a single query text into a vector.
        """
        embedding = self.model.encode(text, convert_to_tensor=False).tolist()
        return embedding

# Example usage (for testing this module)
if __name__ == "__main__":
    embedder = Embedder()
    
    documents = [
        "This is a test document.",
        "Each document will be converted into a vector."
    ]
    doc_embeddings = embedder.embed_documents(documents)
    print(f"Embedded documents (first 5 dimensions of first doc): {doc_embeddings[0][:5]}")

    query = "What is the meaning of life?"
    query_embedding = embedder.embed_query(query)
    print(f"Embedded query (first 5 dimensions): {query_embedding[:5]}")
