# gemini-rag-api

Projeto de estudo em Python com FastAPI, utilizando RAG e Gemini.

## Stack
- Python 3.12
- FastAPI
- uv
- Pydantic Settings
- Gemini API

## Estrutura
- src/gemini_rag_api/core
- src/gemini_rag_api/routers
- src/gemini_rag_api/services
- src/gemini_rag_api/schemas
- tests

## Como executar
```bash
uv sync --extra dev
uv run uvicorn gemini_rag_api.main:app --reload
```

## Endpoint de saúde
- GET /health
