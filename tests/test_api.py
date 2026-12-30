from datetime import UTC, datetime, timedelta


def test_create_url(client):

    response = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    assert response.status_code == 201

    data = response.json()

    assert len(data["code"]) == 6
    assert data["original_url"] == "https://example.com"
    assert data["created_at"] is not None
    assert data["expires_at"] is None


def test_redirect_url(client):

    response = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    assert response.status_code == 201

    code = response.json()["code"]

    response = client.get(
        f"/{code}",
        follow_redirects=False,
    )

    assert response.status_code == 302
    assert response.headers["location"] == (
        "https://example.com"
    )


def test_unknown_code(client):

    response = client.get("/unknown-code")

    assert response.status_code == 404


def test_invalid_url(client):

    response = client.post(
        "/urls",
        json={"url": "invalid-url"},
    )

    assert response.status_code == 400


def test_missing_url(client):

    response = client.post("/urls", json={})

    assert response.status_code == 422


def test_health_check(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_expired_url(client):

    expired_at = (
        datetime.now(UTC)
        - timedelta(days=1)
    )

    response = client.post(
        "/urls",
        json={
            "url": "https://example.com",
            "expires_at": expired_at.isoformat(),
        },
    )

    assert response.status_code == 201

    code = response.json()["code"]

    response = client.get(
        f"/{code}",
        follow_redirects=False,
    )

    assert response.status_code == 410

def test_non_expired_url(client):

    expires_at = (
        datetime.now(UTC)
        + timedelta(days=1)
    )

    response = client.post(
        "/urls",
        json={
            "url": "https://example.com",
            "expires_at": expires_at.isoformat(),
        },
    )

    assert response.status_code == 201

    code = response.json()["code"]

    response = client.get(
        f"/{code}",
        follow_redirects=False,
    )

    assert response.status_code == 302

from app import url_service


def test_code_collision(client, monkeypatch):

    codes = iter([
        "abc123",
        "abc123",
        "xyz789",
    ])

    monkeypatch.setattr(
        url_service,
        "generate_code",
        lambda: next(codes),
    )

    first = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    second = client.post(
        "/urls",
        json={"url": "https://collexium.store"},
    )

    assert first.status_code == 201
    assert second.status_code == 201

    assert first.json()["code"] == "abc123"
    assert second.json()["code"] == "xyz789"

def test_collision_retry_limit(client, monkeypatch):

    monkeypatch.setattr(
        url_service,
        "generate_code",
        lambda: "abc123",
    )

    first = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    assert first.status_code == 201

    second = client.post(
        "/urls",
        json={"url": "https://collexium.store"},
    )

    assert second.status_code == 503

def test_reserved_code(client, monkeypatch):
    codes = iter(["health", "abc123"])

    monkeypatch.setattr(
        url_service,
        "generate_code",
        lambda: next(codes),
    )

    response = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    assert response.status_code == 201
    assert response.json()["code"] == "abc123"

    health_response = client.get("/health")

    assert health_response.status_code == 200
    assert health_response.json() == {"status": "healthy"}

def test_invalid_expiry(client):
    response = client.post(
        "/urls",
        json={
            "url": "https://example.com",
            "expires_at": "2027-02-01T10:00:00",
        },
    )

    assert response.status_code == 422

def test_retry_count(client, monkeypatch):
    monkeypatch.setattr(
        url_service,
        "generate_code",
        lambda: "abc123",
    )

    first = client.post(
        "/urls",
        json={"url": "https://example.com"},
    )

    assert first.status_code == 201

    attempts = 0

    def mock_generate_code():
        nonlocal attempts
        attempts += 1
        return "abc123"

    monkeypatch.setattr(
        url_service,
        "generate_code",
        mock_generate_code,
    )

    second = client.post(
        "/urls",
        json={"url": "https://collexium.store"},
    )

    assert second.status_code == 503
    assert attempts == 5