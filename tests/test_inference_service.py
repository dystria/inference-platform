from app.services.inference_service import process_text

def test_process_text():
    valid = process_text("Hello world")

    assert valid["original"] == "Hello world" 
    assert valid["chars"] == 11
    assert valid["words"] == 2
    assert valid["uppercase"] == "HELLO WORLD"

def test_empty_text():
    valid = process_text("")

    assert valid["original"] == "" 
    assert valid["chars"] == 0
    assert valid["words"] == 0
    assert valid["uppercase"] == ""

def test_multiple_spaces():
    valid = process_text("Hello   world")

    assert valid["original"] == "Hello   world" 
    assert valid["chars"] == 13
    assert valid["words"] == 2
    assert valid["uppercase"] == "HELLO   WORLD"