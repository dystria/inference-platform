

def process_text(text: str) -> dict:

    output = {}
    
    output["original"] = text
    output["chars"] = len(text)
    output["words"] = len(text.split())
    output["uppercase"] = text.upper()

    return output 