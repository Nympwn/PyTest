def fibonacci(n):
    if n < 0:
        raise ValueError('n не может быть меньше нуля.')
    if n in (0, 1):
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def duplicates(n):
    return len(n) != len(set(n))

def average(n):
    if not n:
        return []
    av = sum(n) / len(n)
    return [num for num in n if num > av]

