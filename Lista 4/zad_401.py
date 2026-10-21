import numpy as np
from typing import Callable

TOO_SMALL_INTERVAL = "Length of interval is smaller than tolerations"
TOO_MANY_ITERATIONS = "Function reached maximum number of iterations"
NEWTON_METHOD_LEFT_INTERVAL = "Newton method cannot find solution in given interval"


class FindZeros:
    def __init__(
        self,
        function: Callable[[float], float],
        derivative: Callable[[float], float],
        a: float,
        b: float,
        tolerance: float,
    ):
        self.function = function
        self.derivative = derivative
        self._a = a
        self._b = b
        self.tolerance = tolerance
        self.flops = 0

    def bisection(self):
        _a = self._a
        _b = self._b

        iterations = 0
        self.flops = 0

        while True:
            iterations += 1
            if abs(_a - _b) <= self.tolerance:
                return TOO_SMALL_INTERVAL

            if iterations == 100:
                return TOO_MANY_ITERATIONS

            _c = (_a + _b) / 2
            function_c = self.function(_c)
            self.flops += 2

            if np.isclose(function_c, 0):
                return _c, function_c, iterations, self.flops

            function_a = self.function(_a)
            function_b = self.function(_b)

            if np.isclose(function_a, 0):
                return _a, function_a, iterations, self.flops

            if np.isclose(function_b, 0):
                return _b, function_b, iterations, self.flops

            _a, _b = self._update_limits(
                _a,
                _b,
                _c,
                function_a,
                function_b,
                function_c,
            )

    def Brent(self):
        _a = self._a
        _b = self._b

        iterations = 0
        self.flops = 0

        while True:
            iterations += 1
            _c = (_a + _b) / 2
            function_c = self.function(_c)
            self.flops += 2

            if np.isclose(function_c, 0):
                return _c, function_c, iterations, self.flops

            function_a = self.function(_a)
            function_b = self.function(_b)

            if np.isclose(function_a, 0):
                return _a, function_a, iterations, self.flops

            if np.isclose(function_b, 0):
                return _b, function_b, iterations, self.flops

            X = -(
                _a * function_b * function_c * (function_b - function_c)
                + _b * function_c * function_a * (function_c - function_b)
                + _c * function_a * function_b * (function_a - function_b)
            ) / (
                (function_a - function_b)
                * (function_b - function_c)
                * (function_c - function_b)
            )
            self.flops += 21

            _a, _b = self._update_limits(
                _a,
                _b,
                _c,
                function_a,
                function_b,
                function_c,
            )

            if (_a <= X) and (X <= _b):
                return X, self.function(X), iterations, self.flops

    def secants(self):
        x_n_minus_1 = self._a
        x_n = self._b

        iterations = 0
        self.flops = 0

        while True:
            iterations += 1
            if abs(x_n_minus_1 - x_n) <= self.tolerance:
                return TOO_SMALL_INTERVAL

            if iterations == 100:
                return TOO_MANY_ITERATIONS

            if np.isclose(function_x_n_minus_1 := self.function(x_n_minus_1), 0):
                return x_n_minus_1, function_x_n_minus_1, iterations, self.flops

            if np.isclose(function_x_n := self.function(x_n), 0):
                return x_n, function_x_n, iterations, self.flops

            x_n_minus_1, x_n = x_n, (
                function_x_n * x_n_minus_1 - function_x_n_minus_1 * x_n
            ) / (function_x_n - function_x_n_minus_1)

            self.flops += 5

    def Newton(self):
        _a = self._a
        _b = self._b

        iterations = 0
        self.flops = 0

        function_a = self.function(_a)
        function_b = self.function(_b)

        if np.isclose(function_a, 0):
            return _a, function_a, iterations, self.flops

        if np.isclose(function_b, 0):
            return _b, function_b, iterations, self.flops

        _x = _a
        function_x = function_a
        derivative_x = self.derivative(_a)

        while True:
            iterations += 1

            if iterations == 100:
                return TOO_MANY_ITERATIONS

            _x = _x - function_x / derivative_x
            self.flops += 2

            if (_x < _a) or (_x > _b):
                raise ValueError(NEWTON_METHOD_LEFT_INTERVAL)

            function_x = self.function(_x)
            derivative_x = self.derivative(_x)

            if np.isclose(function_x, 0):
                return _x, function_x, iterations, self.flops

    def _update_limits(
        self,
        _a,
        _b,
        _c,
        function_a,
        function_b,
        function_c,
    ):
        if function_a * function_c < 0:
            self.flops += 1
            return _a, _c
        elif function_b * function_c < 0:
            self.flops += 1
            return _c, _b
        else:
            raise ValueError("Cannot proceed")


def funkcja(x: float):
    return np.tan(np.pi - x) - x


def funkcja_pochodna(x: float):
    return -1 / (np.cos(np.pi - x)) ** 2 - 1


if __name__ == "__main__":
    zeros = FindZeros(funkcja, funkcja_pochodna, -4.7, -1.6, 1e-10)

    s = "zeros."
    methods = [
        "bisection",
        "secants",
        "Brent",
        "Newton",
    ]

    for method in methods:
        print(
            "Metoda: {}\nMiejsce zerowe: {}\nWartość funkcji: {}\nIteracje: {}\nMnożenia i dzielenia: {}".format(
                method, *eval("zeros." + method + "()")
            ),
            end="\n\n",
        )
