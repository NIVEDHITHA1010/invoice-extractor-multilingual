"""
Tests for invoice-extractor-multilingual
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200

def test_extract_endpoint_exists():
    """Test extract endpoint exists"""
    response = client.post("/api/v1/extract")
    # Tests endpoint exists
    assert response.status_code in [200, 422, 500, 503]
