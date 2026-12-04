from app.repositories.job_repository import create_job, get_job, get_all_jobs, delete_job

def process_text(text: str) -> dict:

    output = {}
    
    output["original"] = text
    output["chars"] = len(text)
    output["words"] = len(text.split())
    output["uppercase"] = text.upper()

    return output 

def run_inference(text: str, model: str, max_tokens: int) -> dict:
    
    processed = process_text(text)
    processed["model"] = model
    processed["max_tokens"] = max_tokens

    job_id = create_job(processed)
    
    return get_job(job_id)

def retrieve_job(job_id: str) -> dict | None:
    return get_job(job_id)

def retrieve_all_jobs() -> list:
    return get_all_jobs()

def remove_job(job_id: str) -> bool:
    return delete_job(job_id)