from itertools import product
from functools import partial
import numpy as np
import matplotlib.pyplot as plt


def wykladnicza(x, a, b):
    return a * np.exp(b * x)


def squared_errors(x_data, y_data, func):
    return np.sum((y_data - func(x_data)) ** 2)


def least_squared_errors(
    x_data, y_data, func, a_range, b_range, a_starting_value, b_starting_value
):
    current_least_squares = np.inf
    current_a = a_starting_value
    current_b = b_starting_value
    for a, b in product(a_range, b_range):
        if (
            SE := squared_errors(x_data, y_data, partial(func, a=a, b=b))
        ) < current_least_squares:
            current_least_squares = SE
            current_a = a
            current_b = b

    return current_a, current_b


def least_squared_errors_2(x_data, y_data):
    transformed_y_data = np.log(y_data)
    transformed_y_mean = np.mean(transformed_y_data)
    x_mean = np.mean(x_data)
    b = np.sum((x_data - x_mean) * (transformed_y_data)) / np.sum(
        (x_data - x_mean) ** 2
    )
    A = transformed_y_mean - b * x_mean
    a = np.exp(A)
    return a, b


if __name__ == "__main__":
    x_data = np.array([1.2, 2.8, 4.3, 5.4, 6.8, 7.9])
    y_data = np.array([7.5, 16.1, 38.9, 67.0, 146.6, 266.2])

    a1, b1 = least_squared_errors(
        x_data,
        y_data,
        wykladnicza,
        np.linspace(-10, 10, 500),
        np.linspace(-10, 10, 500),
        1.5,
        1.5,
    )

    a2, b2 = least_squared_errors_2(x_data, y_data)

    plt.subplot(121)
    plt.plot(
        np.linspace(1, 10, 1000),
        wykladnicza(np.linspace(1, 10, 1000), a1, b1),
        label="dopasownaie funkcji wykładniczej",
    )
    plt.scatter(x_data, y_data, color="C1", label="dane")

    plt.title("Dopasowanie funkcji wykładniczej do danych\nMetoda 1", fontweight="bold")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y$")
    plt.legend()

    plt.subplot(122)
    plt.plot(
        np.linspace(1, 10, 1000),
        wykladnicza(np.linspace(1, 10, 1000), a2, b2),
        label="dopasownaie funkcji wykładniczej",
    )
    plt.scatter(x_data, y_data, color="C1", label="dane")

    plt.title("Dopasowanie funkcji wykładniczej do danych\nMetoda 2", fontweight="bold")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y$")
    plt.legend()

    plt.show()

    print("Odchylenie standardowe dla dopasowania 1:")
    print(np.std((wykladnicza(x_data, a1, b1) - y_data)))

    print("Odchylenie standardowe dla dopasowania 2:")
    print(np.std(wykladnicza(x_data, a2, b2) - y_data))
