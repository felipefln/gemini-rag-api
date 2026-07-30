from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(min_length=1)


class QuerySource(BaseModel):
    chunk_id: str
    source: str
    text: str


class QueryResponse(BaseModel):
    answer: str
    sources: list[QuerySource]
