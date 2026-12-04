from fastapi import FastAPI
from fastapi import HTTPException
from app.routes.inference import router

app = FastAPI(title="Inference Platform")

app.include_router(router)


@app.get("/")
def root():
    return {"landing": "h"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}