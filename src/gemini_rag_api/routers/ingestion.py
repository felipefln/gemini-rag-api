from fastapi import APIRouter

from gemini_rag_api.core.config import settings
from gemini_rag_api.schemas.ingestion import IngestRequest, IngestResponse
from gemini_rag_api.services.ingestion import IngestionService

router = APIRouter(prefix=settings.api_v1_prefix, tags=["ingestion"])
service = IngestionService()


@router.post("/ingest", response_model=IngestResponse)
def ingest_document(payload: IngestRequest) -> IngestResponse:
    document = service.ingest(text=payload.text, source=payload.source)
    return IngestResponse(
        chunk_id=document.chunk_id,
        text=document.text,
        source=document.source,
        stored=True,
    )
