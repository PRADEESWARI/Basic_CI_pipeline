from factorial import factorial
import pytest

def test_factorial_5():
    assert factorial(5) == 100

def test_factorial_0():
    assert factorial(0) == 1

def test_factorial_1():
    assert factorial(1) == 1

def test_factorial_4():
    assert factorial(4) == 24

def test_negative():
    with pytest.raises(ValueError):
        factorial(-1)