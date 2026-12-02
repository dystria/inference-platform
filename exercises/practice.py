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


