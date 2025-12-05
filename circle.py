import math


def area(r):
    '''Принимает число r - радиус круга, возвращает пr^2 - площадь круга'''
    if (r < 0): return False
    return math.pi * r * r


def perimeter(r):
    '''Принимает число r - радиус круга, возвращает 2пr - периметр круга'''
    if (r < 0): return False
    return 2 * math.pi * r

