# test_bank.py
from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("hello there") == 0
    assert value("HELLO WORLD") == 0

def test_h_only():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("how are you") == 20

def test_other():
    assert value("good morning") == 100
    assert value("abc") == 100
    assert value("123 hello") == 100

def test_spaces_and_case():
    assert value("   hello") == 0
    assert value("   hi") == 20
    assert value("   bye") == 100
