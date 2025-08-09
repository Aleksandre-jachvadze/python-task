# test_twttr.py
from twttr import shorten

def test_all_vowels():
    assert shorten("aeiou") == ""
    assert shorten("AEIOU") == ""

def test_no_vowels():
    assert shorten("bcd") == "bcd"

def test_mixed_case():
    assert shorten("CS50") == "CS50"
    assert shorten("Python") == "Pythn"

def test_numbers_and_symbols():
    assert shorten("123!@#") == "123!@#"
    assert shorten("H3ll0!") == "H3ll0!"

def test_sentence():
    assert shorten("Hello World") == "Hll Wrld"
