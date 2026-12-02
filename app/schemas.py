from pydantic import BaseModel, Field


class InferenceRequest(BaseModel):
    text: str = Field(min_length=1)
    model: str = Field(min_length=1)
    max_tokens: int = Field(default=128, ge=1, le=512)