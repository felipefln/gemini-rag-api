from pydantic import BaseModel, Field


class IngestRequest(BaseModel):
    text: str = Field(min_length=1)
    source: str = Field(min_length=1)


class IngestResponse(BaseModel):
    chunk_id: str
    text: str
    source: str
    stored: bool
