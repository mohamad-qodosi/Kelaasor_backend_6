import pytest
from prime_function import is_prime


def test_one():
    assert is_prime(1) == False

def test_two():
    assert is_prime(2) == True

def test_nine():
    assert is_prime(9) == False

def test_zero():
    assert is_prime(0) == False
