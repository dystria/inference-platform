import uuid

jobs = {}


def create_job(data: dict) -> str:
    
    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "job_id": job_id,
        "status": "completed",
        "result": data
    }
    return job_id

def get_job(job_id: str):

    if job_id not in jobs:
        return None
    
    return jobs[job_id]

    # or simply use jobs.get(job_id)

def get_all_jobs() -> list:

    return list(jobs.values())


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
