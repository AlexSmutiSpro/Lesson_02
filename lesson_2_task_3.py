import math


def square(side):
    return math.ceil(side*side)


num_side = int(input('Сторона квадрата : '))
print('Площадь квадрата : ', {square(num_side)})
