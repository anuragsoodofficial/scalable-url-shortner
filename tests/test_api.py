from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_url():
    response = client.post(
        "/urls",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 201

    data = response.json()

    assert len(data["code"]) == 6
    assert data["original_url"] == "https://example.com"


def test_redirect_url():
    response = client.post(
        "/urls",
        json={"url": "https://example.com"}
    )

    code = response.json()["code"]

    response = client.get(
        f"/{code}",
        follow_redirects=False
    )

    assert response.status_code == 302
    assert response.headers["location"] == "https://example.com"

def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_unknown_code():
    response = client.get("/unknown-code")

    assert response.status_code == 404


def test_invalid_url():
    response = client.post(
        "/urls",
        json={"url": "invalid-url"}
    )

    assert response.status_code == 400


def test_missing_url():
    response = client.post("/urls", json={})

    assert response.status_code == 422

def test_url_timestamps():
    response = client.post(
        "/urls",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 201

    data = response.json()

    assert data["created_at"] is not None
    assert data["expires_at"] is None