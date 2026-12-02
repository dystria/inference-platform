from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_inference():
    data = {
    "text": "Hello world",
    "model": "text-processor",
    "max_tokens": 200
    }

    response = client.post("/inference", json=data)
    result = response.json()

    assert response.status_code == 200
    assert result == {
        "original": "Hello world",
        "chars": 11,
        "words": 2,
        "uppercase": "HELLO WORLD",
        "model": "text-processor",
        "max_tokens": 200
    }

def test_empty_text():
    data = {
    "text": "",
    "model": "text-processor",
    "max_tokens": 200
    }
    response = client.post("/inference", json=data)
    assert response.status_code == 422

def test_invalid_max_tokens():
    data = {
    "text": "Hello world",
    "model": "text-processor",
    "max_tokens": 900
    }
    response = client.post("/inference", json=data)
    assert response.status_code == 422

def test_missing_model():
    data = {
    "text": "Hello world",
    "max_tokens": 200
    }
    response = client.post("/inference", json=data)
    assert response.status_code == 422

def test_default_max_tokens():
    data = {
    "text": "Hello world",
    "model": "text-processor"
    }
    response = client.post("/inference", json=data)
    result = response.json()
    assert response.status_code == 200
    assert result["max_tokens"] == 128