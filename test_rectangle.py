from conftest import default_values
from rectangle import rectangle_area
import pytest

def test_area_with_fixture(default_values):
    '''Используем фикстуру для теста'''
    result = rectangle_area(default_values['length'], default_values['width'])
    assert result == 50

@pytest.mark.parametrize(
    'length, width, expected',
    [
        (3, 4, 10),
        (0, 10, 0),
        (2.5, 4, 10)
    ]
)

def test_area_parametrize(length, width, expected):
    assert rectangle_area(length, width) == expected

@pytest.mark.parametrize(
    'length, width',
    [
        (-1, 5),
        (6, -2),
        (-3, -3)
    ]
)

def test_area_with_negative_values(length, width):
    with pytest.raises(ValueError):
        rectangle_area(length, width)

def test_area_positive_numbers():
    assert  rectangle_area(5, 10) == 50

def test_area_with_zero():
    assert rectangle_area(0, 10) == 0
    assert rectangle_area(5, 0) == 0

def test_area_with_floats():
    assert rectangle_area(2.5, 4) == 1.0
    assert rectangle_area(4, 2.5) == 10.0

def test_area_with_equal_sides():
    assert rectangle_area(6, 6) == 36

def test_area_negative_length():
    with pytest.raises(ValueError):
        rectangle_area(-5, 10)

def test_area_negative_width():
    with pytest.raises(ValueError):
        rectangle_area(10, -5)

@pytest.mark.big
def test_area_large_numbers():
    '''Тестирование на очень больших числах'''
    result = rectangle_area(10**6, 10**6)
    assert result == 10**12