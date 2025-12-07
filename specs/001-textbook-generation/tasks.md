# Tasks: AI-Native Textbook Generation

**Input**: Design documents from `specs/001-textbook-generation/`
**Prerequisites**: plan.md, spec.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [ ] T001 [P] Initialize Node.js project in `frontend/` and install Docusaurus.
- [ ] T002 [P] Initialize Python project in `backend/` with a `.venv` and install FastAPI.
- [ ] T003 [P] Create basic directory structures in `frontend/` and `backend/` as per `plan.md`.
- [ ] T004 [P] Configure Prettier for the `frontend/` workspace.
- [ ] T005 [P] Configure Black and Ruff for the `backend/` workspace.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [ ] T006 Implement a content ingestion script in `backend/src/scripts/ingest.py` to read markdown files from `frontend/docs/`.
- [ ] T007 [P] Configure the Qdrant client in `backend/src/core/qdrant.py`.
- [ ] T008 [P] Integrate a sentence-transformer model in `backend/src/core/embedder.py`.
- [ ] T009 Create the indexing service in `backend/src/services/indexing.py` to chunk, embed, and store content in Qdrant.
- [ ] T010 Create the basic FastAPI app shell in `backend/src/main.py`.
- [ ] T011 Define API models in `backend/src/models/chat.py` based on `data-model.md`.
- [ ] T012 Implement a shell for the `/chat` endpoint in `backend/src/api/v1/chat.py`.

---

## Phase 3: User Story 1 - Read Textbook (Priority: P1) 🎯 MVP

**Goal**: A student can read all textbook chapters in a clean, navigable web interface.
**Independent Test**: The Docusaurus site can be built and served locally, showing all 6 chapters with correct sidebar navigation.

- [ ] T013 [P] [US1] Create 6 placeholder markdown files in `frontend/docs/` for each chapter.
- [ ] T014 [US1] Configure `docusaurus.config.js` in `frontend/` to correctly build the site with sidebar navigation.
- [ ] T015 [US1] Verify the Docusaurus site builds and serves the placeholder content correctly.

---

## Phase 4: User Story 2 - Ask Questions via RAG Chatbot (Priority: P2)

**Goal**: A student can ask questions and get answers from the RAG chatbot.
**Independent Test**: The chatbot UI can successfully send a query to the backend and display the returned answer.

- [ ] T016 [US2] Implement the core RAG query logic in `backend/src/services/rag.py`.
- [ ] T017 [US2] Complete the `/chat` endpoint in `backend/src/api/v1/chat.py` to use the RAG service.
- [ ] T018 [P] [US2] Create a basic `Chatbot` React component in `frontend/src/theme/Root.js`.
- [ ] T019 [US2] Add state management to the `Chatbot` component for handling user input, loading state, and API responses.
- [ ] T020 [US2] Integrate the `Chatbot` component with the backend `/chat` API.

---

## Phase 5: User Story 3 - Context-Aware Questions (Priority: P3)

**Goal**: A student can select text in the book to ask a context-specific question.
**Independent Test**: Highlighting text in a chapter displays an "Ask AI" button, which opens the chatbot with the selected context.

- [ ] T021 [US3] Add a global script in `frontend/` to detect text selection within the main content area.
- [ ] T022 [US3] Create an "Ask AI" button component that appears on text selection in `frontend/src/components/AskAIButton.js`.
- [ ] T023 [US3] When the "Ask AI" button is clicked, modify the chatbot state to include the selected text as context for the next query.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and deployment readiness.

- [ ] T024 [P] Generate a `requirements.txt` for the `backend/` using `pip freeze`.
- [ ] T025 [P] Create a `render.yaml` file for deploying the backend to Render.
- [ ] T026 Add structured logging (e.g., using `loguru`) to the backend API.
- [ ] T027 Finalize and validate all steps in `quickstart.md`.
- [ ] T028 Perform a final review of the UI for cleanliness and responsiveness.

---

## Dependencies & Execution Order

- **Setup (Phase 1)** must be completed first.
- **Foundational (Phase 2)** depends on Setup and blocks all user stories.
- **User Stories (Phase 3+)** can begin after the Foundational phase is complete.
  - **US1** is the highest priority and represents the MVP.
  - **US2** can be worked on after US1, as it relies on the content being present.
  - **US3** depends on US2 (the chatbot UI).

## Implementation Strategy

1.  **MVP First (User Story 1)**: Complete phases 1, 2, and 3 to have a deployable textbook without the RAG feature.
2.  **Incremental Delivery**: Add US2 for the core chatbot functionality, then US3 for the enhanced context-aware feature.
3.  **Polish**: Complete the final phase for production readiness.
