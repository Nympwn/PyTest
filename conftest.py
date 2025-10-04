import pytest

@pytest.fixture
def default_values():
    '''Фикстура возвращает стандартные значения ширины и длины'''
    return {'length': 5, 'width': 10}