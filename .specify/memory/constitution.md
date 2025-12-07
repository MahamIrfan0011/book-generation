<!--
---
Sync Impact Report
---
- **Version Change**: 0.0.0 → 1.0.0
- **New Principles**:
  - I. Simplicity
  - II. Accuracy
  - III. Minimalism
  - IV. Fast Builds
  - V. Free-Tier Architecture
  - VI. RAG answers ONLY from book text
- **Added Sections**:
  - Key Features
  - Success Criteria
- **Templates Checked**:
  - ✅ `.specify/templates/plan-template.md`
  - ✅ `.specify/templates/spec-template.md`
  - ✅ `.specify/templates/tasks-template.md`
- **Follow-up TODOs**: None
-->
# Physical AI & Humanoid Robotics — Essentials Constitution

## Core Principles

### I. Simplicity
Prioritize clarity and ease of understanding in both the content and the implementation. Avoid unnecessary complexity.

### II. Accuracy
Ensure all technical information is correct, up-to-date, and well-researched. The RAG chatbot must provide answers based solely on the book's content.

### III. Minimalism
Keep the project lightweight. This applies to the UI, the number of dependencies, and the overall architecture. Focus on essential features.

### IV. Fast Builds
Optimize the development and deployment process for speed. Ensure quick iteration cycles and a smooth developer experience.

### V. Free-Tier Architecture
All components of the project must be deployable and operable within the free tiers of the selected cloud services (e.g., GitHub Pages, Neon, Qdrant). Avoid solutions that require paid plans.

### VI. RAG answers ONLY from book text
The Retrieval-Augmented Generation (RAG) system must be strictly limited to the content of the textbook. This ensures the accuracy and relevance of the chatbot's responses.

## Key Features

- Docusaurus textbook
- RAG chatbot (Qdrant + Neon + FastAPI)
- Select-text → Ask AI
- Optional Urdu / Personalize features

## Success Criteria

- Build success
- Accurate chatbot
- Clean UI
- Smooth GitHub Pages deployment

## Governance

This Constitution is the single source of truth for project principles and governance. All development, code reviews, and architectural decisions must align with this document. Amendments require a documented proposal, review, and approval process. A migration plan must be provided for any changes that impact existing architecture or workflows.

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07