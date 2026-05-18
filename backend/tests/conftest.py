import pytest
from fastapi.testclient import TestClient
from app.api.app import create_app


@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)
