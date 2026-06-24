"""
test_main.py - Test suite for Token Generator API
==================================================
Uses FastAPI's built-in TestClient (backed by httpx) to run
unit and integration tests against all three endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from main import app, generate

# ---------------------------------------------------------------------------
# Shared TestClient instance
# ---------------------------------------------------------------------------
client = TestClient(app)


# ===========================================================================
# Tests for the helper function: generate()
# ===========================================================================

class TestGenerateFunction:
    """Unit tests for the generate() helper."""

    def test_default_length(self):
        """Token should be 32 characters by default."""
        token = generate()
        assert len(token) == 32

    def test_custom_length(self):
        """Token length should match the requested size."""
        for length in [8, 16, 64, 128]:
            assert len(generate(length)) == length

    def test_alphanumeric_only(self):
        """Token should contain only letters and digits."""
        token = generate(200)
        assert token.isalnum(), f"Non-alphanumeric character found: {token}"

    def test_uniqueness(self):
        """Two consecutive tokens should (almost certainly) differ."""
        assert generate() != generate()


# ===========================================================================
# Tests for GET / (HTML welcome page)
# ===========================================================================

class TestRootEndpoint:
    """Tests for the HTML welcome / home page."""

    def test_status_200(self):
        response = client.get("/")
        assert response.status_code == 200

    def test_content_type_html(self):
        response = client.get("/")
        assert "text/html" in response.headers["content-type"]

    def test_welcome_message_present(self):
        response = client.get("/")
        assert "Mark" in response.text

    def test_page_contains_form_elements(self):
        response = client.get("/")
        assert "Generate Token" in response.text
        assert "Get Checksum" in response.text


# ===========================================================================
# Tests for GET /token
# ===========================================================================

class TestGetTokenEndpoint:
    """Tests for the random-token generation endpoint."""

    def test_status_200(self):
        response = client.get("/token")
        assert response.status_code == 200

    def test_response_has_token_key(self):
        data = client.get("/token").json()
        assert "token" in data

    def test_token_is_string(self):
        data = client.get("/token").json()
        assert isinstance(data["token"], str)

    def test_token_length(self):
        data = client.get("/token").json()
        assert len(data["token"]) == 32

    def test_tokens_are_unique(self):
        """Two successive calls should return different tokens."""
        t1 = client.get("/token").json()["token"]
        t2 = client.get("/token").json()["token"]
        assert t1 != t2


# ===========================================================================
# Tests for POST /tokenize
# ===========================================================================

class TestTokenizeEndpoint:
    """Tests for the text-checksum endpoint."""

    def _post(self, text: str):
        return client.post("/tokenize", json={"text": text})

    def test_status_200(self):
        assert self._post("hello").status_code == 200

    def test_response_keys(self):
        data = self._post("hello").json()
        assert "text" in data
        assert "checksum" in data
        assert "token" in data

    def test_original_text_echoed(self):
        data = self._post("ABC Project").json()
        assert data["text"] == "ABC Project"

    def test_checksum_is_sha256(self):
        """SHA-256 hex digest is always 64 characters."""
        data = self._post("Mark").json()
        assert len(data["checksum"]) == 64
        assert all(c in "0123456789abcdef" for c in data["checksum"])

    def test_known_checksum(self):
        """Verify deterministic SHA-256 output for a known input."""
        import hashlib
        text = "Hello, World!"
        expected = hashlib.sha256(text.encode()).hexdigest()
        data = self._post(text).json()
        assert data["checksum"] == expected

    def test_empty_string(self):
        """Empty string should still return a valid checksum."""
        data = self._post("").json()
        assert len(data["checksum"]) == 64

    def test_missing_text_field_returns_422(self):
        """Omitting the required 'text' field should return HTTP 422."""
        response = client.post("/tokenize", json={})
        assert response.status_code == 422

    def test_wrong_method_returns_405(self):
        """GET /tokenize should not be allowed."""
        response = client.get("/tokenize")
        assert response.status_code == 405

    def test_same_text_same_checksum(self):
        """Checksum must be deterministic — same input, same output."""
        c1 = self._post("deterministic").json()["checksum"]
        c2 = self._post("deterministic").json()["checksum"]
        assert c1 == c2

    def test_different_text_different_checksum(self):
        c1 = self._post("foo").json()["checksum"]
        c2 = self._post("bar").json()["checksum"]
        assert c1 != c2
