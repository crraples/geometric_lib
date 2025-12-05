
def area(a):
    '''Принимает число a - сторону квадрата, возвращает квадрат числа a - площадь квадрата'''
    if (a < 0): return False
    return a * a


def perimeter(a):
    '''Принимает число a, возвращает a, умноженное на 4, - периметр квадрата'''
    if (a < 0): return False
    return 4 * a
