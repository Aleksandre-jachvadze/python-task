# test_plates.py
from plates import is_valid

def test_starts_with_two_letters():
    assert is_valid("CS50") == True
    assert is_valid("C50") == False
    assert is_valid("1CS50") == False
    assert is_valid("A2") == False

def test_length():
    assert is_valid("CS") == True
    assert is_valid("CS50AA") == True
    assert is_valid("CS50AAA") == False
    assert is_valid("C") == False

def test_numbers_at_end():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False
    assert is_valid("CS50P") == False
    assert is_valid("CS5") == True

def test_no_punctuation():
    assert is_valid("CS.50") == False
    assert is_valid("CS 50") == False
    assert is_valid("CS-50") == False

def test_only_letters():
    assert is_valid("HELLO") == True
    assert is_valid("WORLD") == True
