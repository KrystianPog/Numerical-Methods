import numpy as np


def simpsons_rule(func, func_min, func_max, number_of_nodes):
    m = number_of_nodes - 1
    h = (func_max - func_min) / m
    x_values = np.linspace(func_min, func_max, number_of_nodes)
    y_values = func(x_values)

    area = (
        h
        / 3
        * (
            y_values[0]
            + 4 * np.sum(y_values[1::2])
            + 2 * np.sum(y_values[2:-1:2])
            + y_values[-1]
        )
    )

    return area


if __name__ == "__main__":
    a, b = -1, 1
    func = lambda x: np.cos(2 * np.arccos(x))

    for n in [3, 5, 7]:
        integral_result = simpsons_rule(func, a, b, n)
        print(f"Wynik całkowania dla {n} węzłów: {integral_result}")
