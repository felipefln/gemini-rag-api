from fastapi import APIRouter

from gemini_rag_api.core.config import settings
from gemini_rag_api.schemas.query import QueryRequest, QueryResponse, QuerySource
from gemini_rag_api.services.ingestion import IngestionService

router = APIRouter(prefix=settings.api_v1_prefix, tags=["query"])
service = IngestionService()


@router.post("/query", response_model=QueryResponse)
def query_documents(payload: QueryRequest) -> QueryResponse:
    documents = service.retrieve(payload.question)
    sources = [
        QuerySource(chunk_id=document.chunk_id, source=document.source, text=document.text)
        for document in documents
    ]
    answer = (
        "Baseado nos documentos armazenados, "
        f"a resposta para '{payload.question}' é inferida a partir de {len(sources)} contexto(s)."
    )
    return QueryResponse(answer=answer, sources=sources)
