def find_number(a, b):
    list_number = []
    if not a and b:
        return []
    for i in a:
        for y in b:
            if i == y:
                list_number.append(i)
    return list(set(list_number))

def find_vowels_words(word):
    vowels = 'аеёиоуыэюяАЕЁИОУЫЭЮЯ'
    words = word.split()
    list_vowels_word = []
    if words == []:
        return []
    for w in words:
        if w and w[0] in vowels:
            list_vowels_word.append(w)
    return list_vowels_word

'''
Пыталась добавить функцию lower и replace для удаления знаков препинания и больших букв, но получаю ошибку:
AttributeError: 'builtin_function_or_method' object has no attribute 'split'
Причину ошибки понять не могу, но без этих функций код работает. 
'''