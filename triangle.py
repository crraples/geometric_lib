def triangle_area(a, h): 
    '''Принимает сторону a и высоту h, возвращает площадь треугольника со стороной a и высотой h'''
    if (a < 0 or h < 0):
        return False
    return a * h / 2 

def triangle_perimeter(a, b, c): 
    '''Принимает сторонами a,b,c и возвращает периметр треугольника с данными сторонами'''
    if (b < (a+c)): 
        return False
    
    if (b < 0 or a < 0 or c < 0):
        return False
    return a + b + c

