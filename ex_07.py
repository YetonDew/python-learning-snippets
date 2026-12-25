#!/usr/bin/env python

import functools


def history(func):
    logs = []
    @functools.wraps(func)
    def wrapper(*args):
        result = func(*args)
        logs.append((args, result))
        return result

    def getHistory():
        text = ""
        for args, result in logs:
            text += f"{args} ->  {result}\n"
        return text

    wrapper.history = getHistory
    return wrapper


def positive(func):
    def wrapper(*args):
        for n in args:
            if isinstance(n, (int, float)):
                if n < 0:
                    raise ValueError(f"negative argument {n} in fun")
        return func(*args)
    return wrapper


@history
@positive
def fun(*args):
    return sum(args) / len(args)


print(fun(1, 2))
print(fun(1, 2, 3))
print(fun(4, 6))

print('History:\n' + fun.history())

r = fun(2, -2, 3)
