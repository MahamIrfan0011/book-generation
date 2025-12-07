# Research & Decisions

This document records the research and decisions made to resolve ambiguities in the initial plan.

## 1. Metadata Storage with Qdrant/Neon

- **Decision**: Do not use Neon for metadata storage.
- **Rationale**: The project requires storing only basic metadata (e.g., chapter, section) alongside the text embeddings. Qdrant's payload feature is designed for this purpose and is sufficient for the project's needs. Introducing a separate PostgreSQL database (Neon) would add unnecessary complexity, violating the constitutional principles of "Simplicity" and "Minimalism".
- **Alternatives considered**: Using Neon for structured metadata. This was rejected as an over-complication for the current scope.

## 2. Frontend Testing Scope

- **Decision**: Defer formal frontend unit/integration testing for the initial version.
- **Rationale**: The core of this project is the content and the RAG pipeline. While a clean UI is a success criterion, the complexity of the frontend React components is expected to be low. To adhere to the "Simplicity" and "Fast Builds" principles, the initial testing focus will be on the backend API and end-to-end testing of the primary user journeys.
- **Alternatives considered**: Implementing a full test suite with Jest and React Testing Library. This was deferred to a future version to accelerate initial delivery.

## 3. Free-Tier Backend Hosting

- **Decision**: Use **Render** for hosting the FastAPI backend.
- **Rationale**: Render provides a free tier that is well-suited for a lightweight FastAPI application. It offers automatic Git-based deployments, which aligns with the "Fast Builds" principle, and is generally considered easier to set up than some alternatives. This choice provides a good balance of features, ease of use, and cost-effectiveness for this project.
- **Alternatives considered**:
  - **Fly.io**: A strong alternative with a generous free tier, but can have a steeper learning curve for configuration.
  - **Heroku**: Its current free tier is more restrictive and less suitable for this project.
