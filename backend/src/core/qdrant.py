import os
from qdrant_client import QdrantClient

def get_qdrant_client():
    """
    Initializes and returns a QdrantClient instance.
    The Qdrant host and API key are read from environment variables.
    """
    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_api_key = os.getenv("QDRANT_API_KEY")

    if qdrant_host == "localhost":
        # For local testing, use a local Qdrant instance
        client = QdrantClient(":memory:")  # Or specify a path for persistence
        print("Qdrant client initialized for local in-memory instance.")
    else:
        # For cloud deployment
        if not qdrant_api_key:
            raise ValueError("QDRANT_API_KEY environment variable not set for cloud Qdrant.")
        client = QdrantClient(
            host=qdrant_host,
            api_key=qdrant_api_key,
        )
        print(f"Qdrant client initialized for host: {qdrant_host}")
    return client

# Example usage (for testing this module)
if __name__ == "__main__":
    client = get_qdrant_client()
    # You can add some client operations here to test connectivity
    print("Qdrant client object created:", client)
