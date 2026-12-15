from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_version() -> None:
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": "1"}


def test_openapi_version_matches_version_endpoint() -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["version"] == client.get("/version").json()["version"]
