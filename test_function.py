import pytest
from function import *

def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(9) == 34

def test_fibonacci_negative():
    with pytest.raises(ValueError):
        fibonacci(-5)

def test_duplicates():
    assert duplicates([1, 2, 3, 1]) is True
    assert duplicates([1, 2, 3]) is False
    assert duplicates([]) is False

def test_average():
    assert average([1, 2, 3, 4, 5]) == [4, 5]
    assert average([9, 9, 9]) == []
    assert average([]) == []