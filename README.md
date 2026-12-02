# AI Document Q&A Backend (`rag-doc-api`)

Production-style REST API built with **FastAPI**, **PostgreSQL (`pgvector`)**, **SQLAlchemy**, **Alembic**, and **OpenAI API** for uploading PDF documents and querying them with Retrieval-Augmented Generation (RAG) and structured citations.

> **Status:** In active development (Day 1 — project scaffold, FastAPI healthcheck, and Docker Compose with `pgvector`).

## Tech Stack
- **Backend:** Python 3.12, FastAPI, Pydantic
- **Database:** PostgreSQL 16 + `pgvector`, SQLAlchemy, Alembic
- **AI / RAG:** OpenAI API (Embeddings + Structured Outputs)
- **DevOps & Testing:** Docker, Docker Compose, pytest

## Quick Start (Docker)

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```
2. Start the API and PostgreSQL (`pgvector`):
   ```bash
   docker compose up --build
   ```
3. Open interactive Swagger docs at `http://localhost:8000/docs` or test `GET http://localhost:8000/health`.
