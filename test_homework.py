from homework import find_number
import pytest

def test_find_number(list_number):
    list_a = [-465, -39, 0, 5, 19, 25, 54, 65, 74, 895]
    list_b = [-584, -465, -396, -54, 0, 10, 19, 53, 895, 3242]
    assert list_number [-465, 0, 19, 895]