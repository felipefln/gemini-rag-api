from collections.abc import MutableSequence
from dataclasses import dataclass, field


@dataclass
class StoredDocument:
    chunk_id: str
    text: str
    source: str


@dataclass
class IngestionService:
    documents: MutableSequence[StoredDocument] = field(default_factory=list)

    def ingest(self, text: str, source: str) -> StoredDocument:
        chunk_id = f"chunk-{len(self.documents) + 1}"
        document = StoredDocument(chunk_id=chunk_id, text=text, source=source)
        self.documents.append(document)
        return document

    def retrieve(self, question: str) -> list[StoredDocument]:
        if not self.documents:
            return []

        query = question.lower()
        scored_documents: list[tuple[int, StoredDocument]] = []
        for document in self.documents:
            score = sum(term in document.text.lower() for term in query.split())
            if score > 0:
                scored_documents.append((score, document))

        scored_documents.sort(key=lambda item: item[0], reverse=True)
        return [document for _, document in scored_documents[:3]]