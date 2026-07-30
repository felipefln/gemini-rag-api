from fastapi.testclient import TestClient

from gemini_rag_api.main import create_app


def test_ingest_endpoint_returns_stored_document() -> None:
    app = create_app()
    client = TestClient(app)

    response = client.post(
        "/api/v1/ingest",
        json={"text": "Documento de estudo sobre RAG", "source": "unit-test"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "unit-test"
    assert body["text"] == "Documento de estudo sobre RAG"
    assert body["stored"] is True
    assert body["chunk_id"].startswith("chunk-")
