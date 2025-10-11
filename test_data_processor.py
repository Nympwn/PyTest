import pytest
from data_processor import *

def test_clean_and_split():
    assert clean_and_split('') == []
    assert clean_and_split(' пробел перед предложением') == ['пробел перед предложением']
    assert clean_and_split('пробел после предложения ') == ['пробел после предложения']
    assert clean_and_split('проверка разделения, запятой') == ['проверка разделения', 'запятой']
    assert clean_and_split('') == []

def test_find_common_elements():
    assert find_common_elements([], []) == []
    assert find_common_elements(['огонь', 'вода', 'земля'], ['вода', 'земля', 'воздух']) == ['вода', 'земля']
    assert find_common_elements([15, 13, 19, 18], [18, 19, 14, 12]) == [19, 18]
    assert find_common_elements([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 17, 19], [19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [10, 15, 17, 19]
    assert find_common_elements(['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'], ['sixteen', 'fifteen', 'fourteen', 'thirteen', 'twelve', 'eleven', 'ten', 'nine', 'eight', 'seven', 'six', 'five', 'four', 'three', 'two', 'one']) == ['seven', 'eight']
    assert find_common_elements([' ', ',', '.'], ['.', '!', '/', ',']) == [',', '.']
    assert find_common_elements(['', '', '', ''], ['', '', '', '', '', '', '', '', '', '', '', '']) == ['', '', '', '']

def test_format_name():
    assert format_name('', 'Смирнов', '') == None
    assert format_name('Алексей', '', '') == None
    assert format_name('', '') == None
    assert format_name('Алексей', '') == None
    assert format_name('', 'Смирнов') == None
    assert format_name('', 'Смирнов', 'Эдуардович') ==  None
    assert format_name('Алексей', 'Смирнов') == 'Смирнов А.'
    assert format_name('Алексей', 'Смирнов', 'Эдуардович') == 'Смирнов А. Э'
    assert format_name('Алексей', 'Смирнов', '') == 'Смирнов А.'