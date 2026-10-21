import cmath
import numpy as np


class Polynomial:
    def __init__(self, coefficients):
        self.coefficients = coefficients

    def _laguerre(self, coefficients, precision):
        n = np.size(coefficients) - 1
        x = 0

        polynomial = lambda x: np.sum([x**i * coefficients[i] for i in range(n + 1)])
        derivative = lambda x: np.sum(
            [x**i * coefficients[i + 1] * (i + 1) for i in range(n)]
        )
        second_derivative = lambda x: np.sum(
            [x**i * coefficients[i + 2] * (i + 1) * (i + 2) for i in range(n - 1)]
        )

        while True:
            H = ((n - 1) * derivative(x)) ** 2 - n * (n - 1) * polynomial(
                x
            ) * second_derivative(x)

            dx_minus = n * polynomial(x) / (derivative(x) - cmath.sqrt(H))
            dx_plus = n * polynomial(x) / (derivative(x) + cmath.sqrt(H))

            if np.abs(dx_minus) < np.abs(dx_plus):
                dx = dx_minus
            else:
                dx = dx_plus

            x -= dx
            if np.abs(dx) < precision:
                return x

    def _defl_poly(self, coefficients, x):
        n = len(coefficients) - 1
        coefficients = coefficients[::-1]
        new_coefficients = np.empty(n, dtype=complex)
        new_coefficients[0] = coefficients[0]

        for i in range(1, n):
            new_coefficients[i] = coefficients[i] + new_coefficients[i - 1] * x

        return new_coefficients[::-1]

    def calculate_roots(self, precision=1e-12):
        coefficients = np.copy(self.coefficients)
        n = np.size(coefficients) - 1
        roots = np.zeros(n, dtype=complex)

        for i in range(n):
            x = self._laguerre(coefficients, precision)
            roots[i] = x
            coefficients = self._defl_poly(coefficients, x)

        return roots


if __name__ == "__main__":
    Poly = Polynomial([-84, 30 - 14j, -8 + 5j, 5 + 1j, 1])
    print(Poly.calculate_roots())
