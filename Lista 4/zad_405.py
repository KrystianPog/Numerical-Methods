from LinearEquations import LinearEquations
import numpy as np

TOO_MANY_ITERATIONS = "Function reached maximum number of iterations"
NEWTON_METHOD_LEFT_INTERVAL = "Newton method cannot find solution in given interval"


def function_1(x, y):
    return np.tan(x) - y - 1


def function_2(x, y):
    return np.cos(x) - 3 * np.sin(y)


def partial_x_function_1(x, y):
    return 1 / np.cos(x) ** 2


def partial_y_function_1(x, y):
    return -1


def partial_x_function_2(x, y):
    return -np.sin(x)


def partial_y_function_2(x, y):
    return -3 * np.cos(y)


def function(x, y):
    return np.matrix([function_1(x, y), function_2(x, y)], dtype=np.float64)


def Jacobi_matrix(x, y):
    return np.matrix(
        [
            [partial_x_function_1(x, y), partial_y_function_1(x, y)],
            [partial_x_function_2(x, y), partial_y_function_2(x, y)],
        ],
        dtype=np.float64,
    )


def generalized_Newton(function, Jacobi_matrix_function, x, y):
    iterations = 0
    while True:
        iterations += 1

        if iterations == 100:
            raise ValueError(TOO_MANY_ITERATIONS)

        function_x_y = function(x, y)
        Jacobi_matrix_x_y = Jacobi_matrix_function(x, y)

        if np.allclose(function_x_y, [[0, 0]]):
            return x, y, iterations

        X = (
            (LinearEquations(Jacobi_matrix_x_y).solve_equations(-function_x_y.T))
            + [[x], [y]]
        ).T
        x, y = X[0, 0], X[0, 1]


print(generalized_Newton(function, Jacobi_matrix, 0, 0))
