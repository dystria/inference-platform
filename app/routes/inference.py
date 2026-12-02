from fastapi import APIRouter
from app.schemas import InferenceRequest
from app.services.inference_service import process_text

router = APIRouter(prefix="/inference", tags=["Inference"])

@router.post("")
def create_inference(infer: InferenceRequest):

    inference = process_text(infer.text)
    inference["model"] = infer.model
    inference["max_tokens"] = infer.max_tokens

    return inference