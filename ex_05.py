#!/usr/bin/env python
from functools import reduce

def fun(obj):
    match obj:
        case [x]:
            return (x,)
        case [f, *rest] if callable(f) and f.__code__.co_argcount == 1:
            return [f(x) for x in rest]
        case [f, *rest] if callable(f) and f.__code__.co_argcount == 2:
            return reduce(f, rest)
        case str():
            return list(obj)
        case int() | float():
            return float(obj)
        case _:
            raise TypeError("unsupported type")

print(fun(5))
print(fun((5,)))
print(fun((lambda x: x**2, 2, 3, 4)))
print(fun([lambda x: x**3, 2, 3, 4]))
print(fun((lambda x, y: x + 2*y, 2, 3, 4)))
print(fun([lambda x, y: 2*x + y, 2, 3, 4]))
print(fun("Hello!"))
try:
    print(fun({1:'one', 2:'two'}))
except TypeError:
    print('Wrong type')
