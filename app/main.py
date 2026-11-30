from fastapi import FastAPI

app = FastAPI(title="Inference Platform")


@app.get("/")
def root():
    return {"message": "Inference Platform API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}