from homework import *
import pytest

def test_find_number():
    assert find_number([1, 2, 3, 4, 5], [2, 6, 4, 7]) == [2, 4]
    assert find_number([-5, 10, 16, -564], [-5, -564]) == [-5, -564]
    assert find_number([],  []) == []

def test_find_vowels_words():
    assert find_vowels_words('Сложнее всего начать действовать, все остальное зависит только от упорства') == ['остальное', 'от', 'упорства']
    assert find_vowels_words('Игра закончилась победой нашей команды') == ['Игра']
    assert find_vowels_words('') == []