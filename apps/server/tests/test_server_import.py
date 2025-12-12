"""Tests for the server application."""

from fastapi.testclient import TestClient

from healio_test_case_repo.server import app


def test_import() -> None:
    """Test that server app can be imported."""
    assert app


def test_hello_endpoint() -> None:
    """Test the hello world endpoint."""
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_health_endpoint() -> None:
    """Test the health check endpoint."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
