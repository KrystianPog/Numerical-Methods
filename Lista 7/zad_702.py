import numpy as np
import matplotlib.pyplot as plt
from zad_701 import euler_method, runge_kutta_4


if __name__ == "__main__":
    func = lambda x, y: np.sin(y)
    f0 = 1
    T = [0, 0.5]
    h = 0.1

    t, y1 = euler_method(func, f0, T, h)
    plt.plot(t, y1, label="Metoda Eulera")

    t, y2 = runge_kutta_4(func, f0, T, h)
    plt.plot(t, y2, label="Metoda Rungego-Kutty")

    plt.title("Porównanie metody Eulera i Rungego-Kutty czeartego rzędu")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y(x)$")

    plt.legend()
    plt.show()
