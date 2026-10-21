import numpy as np
from scipy.interpolate import lagrange
import matplotlib.pyplot as plt


if __name__ == "__main__":
    x = np.array([-2.2, -0.3, 0.8, 1.9])
    y = np.array([15.180, 10.962, 1.920, -2.040])

    func = lagrange(x, y)

    new_x = np.linspace(np.min(x), np.max(x), 1000)
    new_y = func(new_x)

    plt.plot(new_x, new_y, color="C0", label="aproksymacja")
    plt.scatter(x, y, color="C1", label="dane")

    plt.title(f"Aproksymacja dla danych", fontweight="bold")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y$")
    plt.legend()
    plt.show()

    print(func)

    h = 10e-6

    first_derivative = (func(0 + h) - func(0 - h)) / (2 * h)
    second_derivative = (func(0 + h) - 2 * func(0) + func(0 - h)) / (h**2)

    print(f"f'(0) = {first_derivative}, a powiniśmy otrzymac -8.56")
    print(f"f''(0) = {second_derivative}, a powinniśmy otrzymac -0.6")
