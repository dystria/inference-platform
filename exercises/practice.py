# from fastapi import FastAPI

# app = FastAPI(title="practice")

# @app.get("/")

request = {"text": "hi", "model": "a", "max_tokens": 512}

def validate_request(request):

    if "text" not in request or "model" not in request or "max_tokens" not in request:
        return False

    text=request["text"]
    model=request["model"]
    max_tokens=request["max_tokens"]

    if isinstance(text,str) and isinstance(model,str) and type(max_tokens) is int:
        if max_tokens < 1 or max_tokens > 512 or not text or not model:
            return False
        return True

    else:
        return False

print(validate_request(request))


text = "Hello world"

def process_text(text: str) -> dict:

    output = {}
    
    output["original"] = text
    output["letters"] = len(text)
    output["words"] = len(text.split())
    output["uppercase"] = text.upper()

    return output 

print(process_text(text))


import uuid

jobs = {}

def create_job(text: str) -> str:

    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "text": text,
        "status": "pending"
    }
    return job_id

def get_job(job_id: str):

    if job_id not in jobs:
        return None
    
    return jobs[job_id]

    # or simply use jobs.get(job_id)


def update_job(job_id: str, status: str) -> bool:
    if job_id not in jobs:
        return False

    jobs[job_id]["status"] = status
    return True


def delete_job(job_id: str) -> bool:
    if job_id not in jobs:
        return False

    del jobs[job_id]
    return True

job_id = create_job("Hello world")

print("Created:", job_id)
print("Retrieved:", get_job(job_id))

print("Updated:", update_job(job_id, "completed"))
print("Retrieved:", get_job(job_id))

print("Deleted:", delete_job(job_id))
print("Retrieved:", get_job(job_id))

print("Deleted again:", delete_job(job_id))






