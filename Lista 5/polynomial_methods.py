from sympy.abc import x
import sympy
import numpy as np


class Polynomial:
    def __init__(self, *coefficients):
        self.coefficients = coefficients

    def eval(self, x):
        sum = 0
        for coefficient in self.coefficients[::-1]:
            sum = sum * x + coefficient
        return sum


def polynomial_interpolation(x_data, y_data):
    n = len(x_data)
    y = 0
    for i in range(n):
        w = 1.0
        for j in range(n):
            if i != j:
                w = w * (x - x_data[j]) / (x_data[i] - x_data[j])
        y += w * y_data[i]
    return sympy.simplify(y)


def polynomial_approximation(x, y, m):
    n = len(y)
    A = np.zeros((m + 1, m + 1))
    b = np.zeros(m + 1)
    for k in range(m + 1):
        for i in range(m + 1):
            A[k, i] = np.sum([x[j] ** (i + k) for j in range(n)])
        b[k] = np.sum([y[j] * x[j] ** k for j in range(n)])
    return np.linalg.solve(A, b)
