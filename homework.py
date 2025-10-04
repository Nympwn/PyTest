def find_number(a, b):
    list_number = []
    for i in a:
        for y in b:
            if i == y:
                list_number.append(i)
    return print(set(list_number))