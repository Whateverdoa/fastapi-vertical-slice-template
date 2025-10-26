"""
API Tests for Main Application Endpoints

Tests for root and health check endpoints.
"""

import pytest
from fastapi.testclient import TestClient


@pytest.mark.integration
def test_root_endpoint(client: TestClient) -> None:
    """
    Test the root endpoint returns correct information
    """
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["message"] == "Welcome to Order Intake API"
    assert data["version"] == "0.1.0"
    assert "docs" in data
    assert "redoc" in data


@pytest.mark.integration
def test_health_check(client: TestClient) -> None:
    """
    Test the health check endpoint
    """
    response = client.get("/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "order-intake-api"
    assert data["version"] == "0.1.0"


@pytest.mark.integration
def test_openapi_docs(client: TestClient) -> None:
    """
    Test that OpenAPI documentation is accessible
    """
    response = client.get("/openapi.json")
    assert response.status_code == 200

    data = response.json()
    assert data["info"]["title"] == "Order Intake API"
    assert data["info"]["version"] == "0.1.0"
