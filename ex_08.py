#!/usr/bin/env python

import functools


# Definition of checkargs decorator factory

def checkargs(*rules):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args):
            for index,min, max in rules:
                if args[index] < min or args[index] > max:
                    raise ValueError(f"Argument no {index} of {args} out of bounds")
            return func(*args)
        return wrapper
    return decorator


# Definition of minmaxarg decorator

def minmaxarg(func):
    min = None
    max = None
    @functools.wraps(func)
    def wrapper(*args):
        nonlocal min, max
        for numb in args:
            if isinstance(numb, (int, float)):
                if min is None or numb < min:
                    min = numb
                if max is None or numb > max:
                    max = numb
        return func(*args)
    def getminmax():
        return min, max
    wrapper.getminmax = getminmax
    return wrapper

############################################################

@checkargs((1, 0, 255), (2, 0, 255), (3, 0, 255))
@minmaxarg
def color(name, r, g, b):
    return f'Color {name}: {r=}, {g=}, {b=}'


@checkargs((2, 0, 120))
@minmaxarg
def person(fname, lname, age):
    return f'Person {fname} {lname}, {age=}'


############################################################

try:
    print(color("Violet", 238, 130, 238))
    print(color("Salmon", 250, 128, 114))
    print(color("Sienna", 160, 82, 45))
    print(color("Indigo", 75, -1, 130))

except ValueError as e:
    print(e)

print()

try:
    print(person("John", "Dow", 85))
    print(person("Mary", "Lou", 18))
    print(person("Marc", "Poe", 119))
    print(person("Jack", "Lee", 130))

except ValueError as e:
    print(e)

print()

print('Color : min={}, max={}'.format(*color.getminmax()))
print('Person: min={}, max={}'.format(*person.getminmax()))
