def rectangle_area(length, width):
    if length < 0 or width < 0:
        raise ValueError('Длина или ширина не должны быть меньше нуля.')
    return length * width