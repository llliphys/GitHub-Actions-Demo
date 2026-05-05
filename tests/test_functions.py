from src.functions import add, subtract, multiply, divide, power, square_root, logarithm, is_prime
import math

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0 
    assert add(0, 0) == 0
    assert add(-5, -3) == -8

def test_subtract():
    assert subtract(5, 2) == 3
    assert subtract(0, 1) == -1
    assert subtract(-1, -1) == 0
    assert subtract(-5, -3) == -2

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, 1) == -1
    assert multiply(0, 5) == 0
    assert multiply(-5, -3) == 15

def test_divide():
    assert divide(6, 3) == 2
    assert divide(-1, 1) == -1
    assert divide(0, 5) == 0
    assert divide(-5, -1) == 5
    try:
        divide(5, 0)
        assert False, "Expected ValueError for division by zero"
    except ValueError:
        pass

def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(0, 5) == 0
    assert power(-2, 3) == -8

def test_square_root():
    assert square_root(4) == 2
    assert square_root(0) == 0
    try:
        square_root(-1)
        assert False, "Expected ValueError for square root of negative number"
    except ValueError:
        pass    

def test_logarithm():
    assert logarithm(1) == 0
    assert logarithm(math.e) == 1
    assert logarithm(100, 10) == 2
    try:
        logarithm(-1)
        assert False, "Expected ValueError for logarithm of non-positive number"
    except ValueError:
        pass    

def test_is_prime():
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(5) == True
    assert is_prime(1) == False
    assert is_prime(0) == False
    assert is_prime(-1) == False