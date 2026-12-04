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
    assert "job_id" in result
    assert isinstance(result["job_id"], str)
    assert result["job_id"] != ""
    assert result["status"] == "completed"
    assert result["result"] == {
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
    assert result["result"]["max_tokens"] == 128

def test_empty_job_list():

    response = client.get("/inference")
    result = response.json()
    assert response.status_code == 200
    assert result == []

def test_get_inference():
    data = {
    "text": "Hello world",
    "model": "text-processor",
    "max_tokens": 200
    }

    responseid = client.post("/inference", json=data)
    resultid = responseid.json()
    assert responseid.status_code == 200
    assert resultid["result"] == {
        "original": "Hello world",
        "chars": 11,
        "words": 2,
        "uppercase": "HELLO WORLD",
        "model": "text-processor",
        "max_tokens": 200
    }
    job_id = resultid["job_id"]

    response = client.get(f"/inference/{job_id}")
    result = response.json()
    assert response.status_code == 200
    assert result == resultid

def test_get_nonexistent_job():

    job_id = "lol"
    response = client.get(f"/inference/{job_id}")
    result = response.json()
    assert response.status_code == 404
    assert result == {"detail": "Job not found"}

def test_list_inference():
    data1 = {
        "text": "Hello world",
        "model": "text-processor",
        "max_tokens": 200
    }

    data2 = {
        "text": "Penguins are awesome",
        "model": "text-processor",
        "max_tokens": 128
    }

    response1 = client.post("/inference", json=data1)
    response2 = client.post("/inference", json=data2)

    assert response1.status_code == 200
    assert response2.status_code == 200

    job1 = response1.json()
    job2 = response2.json()

    response = client.get("/inference")
    result = response.json()

    assert response.status_code == 200
    assert len(result) == 2
    assert job1 in result
    assert job2 in result

def test_delete_inference():
    data = {
        "text": "Hello world",
        "model": "text-processor",
        "max_tokens": 200
    }

    created = client.post("/inference", json=data)
    assert created.status_code == 200

    job_id = created.json()["job_id"]

    response = client.delete(f"/inference/{job_id}")
    result = response.json()

    assert response.status_code == 200
    assert result == {"message": "Job deleted successfully"}

    responseinv = client.get(f"/inference/{job_id}")
    assert responseinv.status_code == 404

def test_delete_nonexistent_job():

    job_id="lol"
    response = client.delete(f"/inference/{job_id}")
    result = response.json()
    
    assert response.status_code == 404  
    assert result == {"detail": "Job not found"}