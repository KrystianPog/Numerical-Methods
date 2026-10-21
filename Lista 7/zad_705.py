import numpy as np
import matplotlib.pyplot as plt
from zad_701 import runge_kutta_4
from scipy.optimize import bisect


if __name__ == "__main__":

    def func(t, y):
        return np.array([y[1], -(1 - 0.2 * t) * y[0] ** 2])

    T = [0, np.pi / 2]
    h = 0.01

    def find_y_prime(y_prime):
        t, sol = runge_kutta_4(func, [0, y_prime], T, h)

        return 1 - sol[0, -1]

    root = bisect(find_y_prime, 1, 10)

    print(f"y'(0) = {root}")

    f0 = [0, root]
    t, sol = runge_kutta_4(func, f0, T, h)

    print(f"y(pi/2) = {sol[0,-1]}")

    plt.plot(t, sol[0, :])

    plt.title("Rozwiązanie zagadnienia brzegowego", fontweight="bold")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y(x)$")

    plt.show()
