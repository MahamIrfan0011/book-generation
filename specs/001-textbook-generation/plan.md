# Implementation Plan: AI-Native Textbook Generation

**Branch**: `001-textbook-generation` | **Date**: 2025-12-07 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/001-textbook-generation/spec.md`

## Summary

This plan outlines the technical approach for building the AI-Native Textbook with a RAG chatbot. The project will use Docusaurus for the frontend, a FastAPI backend for the RAG service, and Qdrant/Neon for the data layer, all designed to operate within free-tier service limits. The initial focus is on core textbook rendering and the RAG chatbot functionality.

## Technical Context

**Language/Version**: Python 3.11, Node.js 20.x
**Primary Dependencies**: FastAPI, Docusaurus v3, Qdrant-client, a sentence-transformer model
**Storage**: Qdrant (for vectors and metadata payload).
**Testing**: Pytest (backend). Frontend testing is deferred for the initial version.
**Target Platform**: Web. Frontend on GitHub Pages, Backend on Render (free tier).
**Project Type**: Web application (frontend/backend)
**Performance Goals**: Page loads < 2s; RAG p95 response < 3s.
**Constraints**: Must operate within free-tier service limits. No GPU requirements.
**Scale/Scope**: 6 chapters of text, low-to-moderate expected user traffic.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [ ] **Simplicity**: Does the proposed architecture prioritize clarity and avoid unnecessary complexity?
- [ ] **Accuracy**: Is there a clear process for ensuring the RAG system uses only the correct and up-to-date book content?
- [ ] **Minimalism**: Does the plan focus on essential features and avoid unnecessary dependencies?
- [ ] **Fast Builds**: Does the plan support quick iteration cycles?
- [ ] **Free-Tier Architecture**: Does every component in the proposed architecture have a viable free-tier deployment option?
- [ ] **RAG answers ONLY from book text**: Is the RAG pipeline designed to strictly limit its knowledge source to the textbook content?

## Project Structure

### Documentation (this feature)

```text
specs/001-textbook-generation/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (OpenAPI schema)
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
# Web application structure
backend/
├── src/
│   ├── api/             # FastAPI endpoints
│   ├── core/            # Config, startup, etc.
│   ├── services/        # RAG pipeline logic
│   └── models/          # Pydantic models for API
└── tests/

frontend/                # Docusaurus project
├── docs/                # Markdown textbook chapters
├── src/
│   ├── components/      # React components (e.g., Chatbot UI)
│   ├── pages/
│   └── theme/           # Docusaurus theme customizations
└── docusaurus.config.js
```

**Structure Decision**: The project is a web application with a distinct frontend (Docusaurus) and backend (FastAPI for RAG). This structure provides a clean separation of concerns. The `frontend/docs` directory will be the single source of truth for the textbook content, used by both Docusaurus for rendering and the backend for the RAG pipeline.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
