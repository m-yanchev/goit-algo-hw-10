from typing import Callable
import random


def area_under_graf(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    '''Calculate the area under the graph of a function f(x) from a to b using the Monte Carlo method.'''

    if n <= 0:
        raise ValueError("Number of points must be greater than zero")
    
    if a >= b:
        raise ValueError("Lower bound must be less than upper bound")

    # Find the maximum value of f(x) in the interval [a, b]
    max_f = max(f(x) for x in [a + i * (b - a) / n for i in range(n + 1)])

    m = 0
    for _ in range(n):
        x = random.uniform(a, b)
        y = random.uniform(0, max_f)
        if y <= f(x):
            m += 1

    area = (b - a) * max_f * (m / n)
    return area