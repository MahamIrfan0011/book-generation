# Quickstart

This guide provides the basic steps to set up and run the AI-Native Textbook project locally.

## Prerequisites

- Node.js 20.x or higher
- Python 3.11 or higher
- Git

## Frontend (Docusaurus)

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    ```

3.  **Run the development server:**
    ```bash
    npm start
    ```

    The Docusaurus site will be available at `http://localhost:3000`. The textbook content is sourced from the markdown files in the `frontend/docs` directory.

## Backend (FastAPI RAG Service)

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    .\.venv\Scripts\activate  # On Windows
    # source .venv/bin/activate # On Linux/macOS
    ```

3.  **Install dependencies:**
    ```bash
    .\.venv\Scripts\pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the `backend` directory.
    ```
    QDRANT_HOST="localhost" # Or your cloud Qdrant host
    QDRANT_API_KEY=""       # Your Qdrant API key if using cloud
    SENTENCE_TRANSFORMER_MODEL="all-MiniLM-L6-v2" # Or your chosen model
    ```

5.  **Run the indexing script:**
    Process the markdown files from `frontend/docs`, generate embeddings, and load them into Qdrant.
    ```bash
    .\.venv\Scripts\python src/scripts/ingest.py
    ```

6.  **Run the development server:**
    ```bash
    .\.venv\Scripts\uvicorn src.main:app --reload
    ```
    The RAG API will be available at `http://localhost:8000`.

## Running Both

It is recommended to run both the frontend and backend servers in separate terminals to have a fully functional local development environment.
