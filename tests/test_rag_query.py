from fastapi.testclient import TestClient

from gemini_rag_api.main import create_app


def test_query_endpoint_returns_relevant_documents() -> None:
    app = create_app()
    client = TestClient(app)

    client.post(
        "/api/v1/ingest",
        json={"text": "RAG é uma técnica para recuperar contexto relevante", "source": "doc-a"},
    )
    client.post(
        "/api/v1/ingest",
        json={"text": "Gemini ajuda a gerar respostas com base em documentos", "source": "doc-b"},
    )

    response = client.post(
        "/api/v1/query",
        json={"question": "como funciona o RAG"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["answer"].startswith("Baseado")
    assert len(body["sources"]) >= 1
    assert body["sources"][0]["source"] == "doc-a"
