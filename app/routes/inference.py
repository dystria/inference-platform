from fastapi import APIRouter
from fastapi import HTTPException
from app.schemas import InferenceRequest
from app.services.inference_service import run_inference, retrieve_job, retrieve_all_jobs, remove_job

router = APIRouter(prefix="/inference", tags=["Inference"])

@router.post("")
def create_inference(infer: InferenceRequest):

    inference = run_inference(infer.text, infer.model, infer.max_tokens)

    return inference

@router.get("/{job_id}")
def get_inference(job_id: str):

    inference = retrieve_job(job_id)

    if inference is None:
        raise HTTPException(
        status_code=404,
        detail="Job not found"
    )

    return inference

@router.get("")
def list_inference():

    return retrieve_all_jobs()

@router.delete("/{job_id}")
def delete_inference(job_id: str):

   removal = remove_job(job_id)

   if removal is False:
       raise HTTPException(status_code=404, detail="Job not found")

   return {"message": "Job deleted successfully"}