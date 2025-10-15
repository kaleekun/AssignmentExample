#Author -- Kalaiselvan (KaLee)  <---------------------------------------------------------- This says, who has written it --> Important. This is a direct showcase of your command in python language

import operator

def summation(a: int, b: float) -> float:
    """Given an integer and a float provide a sum of the numbers provided !!!
       Usage: summation(2, 3.5) returns 5.5 as the return value"""    # <------------------ This says what this function does and very important to have a meaningful function name and 
    print(a)                                                          #                     explains what this function is intended to do. Preferably, place its usage.
    print(b)
    print(a, b)
    _sum = operator.add(a, b)
    return _sum
