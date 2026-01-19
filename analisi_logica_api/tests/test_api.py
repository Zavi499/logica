"""
Tests for Analisi Logica API
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    with TestClient(app) as c:
        yield c


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    def test_root(self, client):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data

    def test_health(self, client):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


class TestAnalyzeEndpoint:
    """Tests for the analyze endpoint."""

    def test_simple_sentence(self, client):
        """Test analysis of a simple sentence."""
        response = client.post(
            "/analyze",
            json={"text": "Il gatto mangia il topo."}
        )
        assert response.status_code == 200
        data = response.json()
        assert "original_text" in data
        assert "analysis" in data
        assert len(data["analysis"]) > 0

    def test_sentence_with_implied_subject(self, client):
        """Test sentence with implied subject."""
        response = client.post(
            "/analyze",
            json={"text": "Mangio una mela."}
        )
        assert response.status_code == 200
        data = response.json()

        # Should detect implied subject "io"
        categories = [item["category"] for item in data["analysis"]]
        assert "SOGGETTO" in categories

    def test_predicato_nominale(self, client):
        """Test sentence with predicato nominale."""
        response = client.post(
            "/analyze",
            json={"text": "Maria è bella."}
        )
        assert response.status_code == 200
        data = response.json()

        categories = [item["category"] for item in data["analysis"]]
        assert "PREDICATO NOMINALE" in categories or "PREDICATO VERBALE" in categories

    def test_time_complement(self, client):
        """Test sentence with time complement."""
        response = client.post(
            "/analyze",
            json={"text": "Oggi vado al mare."}
        )
        assert response.status_code == 200
        data = response.json()

        categories = [item["category"] for item in data["analysis"]]
        assert "COMPLEMENTO DI TEMPO DETERMINATO" in categories

    def test_manner_complement(self, client):
        """Test sentence with manner complement."""
        response = client.post(
            "/analyze",
            json={"text": "Cammino velocemente."}
        )
        assert response.status_code == 200
        data = response.json()

        categories = [item["category"] for item in data["analysis"]]
        assert "COMPLEMENTO DI MODO O MANIERA" in categories

    def test_empty_text_error(self, client):
        """Test that empty text returns error."""
        response = client.post(
            "/analyze",
            json={"text": ""}
        )
        assert response.status_code == 422  # Validation error

    def test_long_paragraph(self, client):
        """Test analysis of a longer paragraph."""
        text = (
            "Oggi è stata una giornata piuttosto impegnativa, ma anche molto piacevole. "
            "Mi sono svegliato presto, verso le sette, con la luce del sole che filtrava "
            "dalla finestra della mia camera da letto."
        )
        response = client.post(
            "/analyze",
            json={"text": text}
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data["analysis"]) > 5


class TestBatchEndpoint:
    """Tests for batch analysis endpoint."""

    def test_batch_analysis(self, client):
        """Test batch analysis of multiple sentences."""
        response = client.post(
            "/analyze/batch",
            json=[
                {"text": "Il cane corre."},
                {"text": "La casa è grande."}
            ]
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

    def test_batch_limit(self, client):
        """Test batch limit enforcement."""
        sentences = [{"text": f"Frase numero {i}."} for i in range(15)]
        response = client.post("/analyze/batch", json=sentences)
        assert response.status_code == 400


class TestCategoriesEndpoint:
    """Tests for categories endpoint."""

    def test_get_categories(self, client):
        """Test getting all grammar categories."""
        response = client.get("/categories")
        assert response.status_code == 200
        data = response.json()
        assert "categories" in data
        assert "SOGGETTO" in data["categories"]
        assert "PREDICATO_VERBALE" in data["categories"]
