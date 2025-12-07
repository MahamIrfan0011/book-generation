# Data Model

This document describes the data entities for the AI-Native Textbook project. Given the nature of the project, the data model is simple and primarily centered around the unstructured text content of the book.

## Entities

### 1. Chapter

- **Description**: A chapter of the textbook. This is not a database entity but is represented as a physical Markdown (`.md`) file on disk.
- **Attributes**:
  - `title`: The title of the chapter (derived from the file's frontmatter or H1).
  - `content`: The full Markdown content of the chapter.
  - `path`: The relative path to the file (e.g., `docs/01-intro.md`).

### 2. Document Segment (in Vector Store)

- **Description**: When a chapter's content is processed for the RAG pipeline, it is split into smaller segments. Each segment is vectorized and stored in Qdrant.
- **Attributes**:
  - `id`: A unique identifier for the vector (UUID).
  - `vector`: The dense vector representation of the content segment.
  - `payload`: A JSON object containing the source metadata.
    - `source`: The path of the source chapter file (e.g., `docs/01-intro.md`).
    - `content`: The original text content of the segment.

### 3. Chat Query

- **Description**: A user's query sent to the RAG API. This is a transient data model used for the API request.
- **Attributes (as Pydantic model)**:
  - `query`: `string` - The user's question.
  - `context`: `Optional[string]` - The optional selected text from the frontend.

### 4. Chat Response

- **Description**: The response from the RAG API. This is a transient data model used for the API response.
- **Attributes (as Pydantic model)**:
  - `answer`: `string` - The generated answer.
  - `sources`: `List[string]` - A list of source chapter/section identifiers that were used to generate the answer.
