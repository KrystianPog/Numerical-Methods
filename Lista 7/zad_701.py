import numpy as np


def euler_method(func, f0, T, h):
    t = np.arange(T[0], T[1] + h, h)
    sol = np.empty((np.size(f0), np.size(t)), dtype=float)

    sol[:, 0] = f0

    for i in range(np.size(t) - 1):
        sol[:, i + 1] = sol[:, i] + h * func(t[i], sol[:, i])

    if np.size(f0) == 1:
        sol = sol.flatten()

    return t, sol


def runge_kutta_2(func, f0, T, h):
    t = np.arange(T[0], T[1] + h, h)
    sol = np.empty((np.size(f0), np.size(t)), dtype=float)

    sol[:, 0] = f0

    for i in range(np.size(t) - 1):
        k1 = func(t[i], sol[:, i])
        k2 = func(t[i] + h / 2, sol[:, i] + h * k1 / 2)

        sol[:, i + 1] = sol[:, i] + h * k2

    if np.size(f0) == 1:
        sol = sol.flatten()

    return t, sol


def runge_kutta_4(func, f0, T, h):
    t = np.arange(T[0], T[1] + h, h)
    sol = np.empty((np.size(f0), np.size(t)), dtype=float)

    sol[:, 0] = f0

    for i in range(np.size(t) - 1):
        k1 = func(t[i], sol[:, i])
        k2 = func(t[i] + h / 2, sol[:, i] + h * k1 / 2)
        k3 = func(t[i] + h / 2, sol[:, i] + h * k2 / 2)
        k4 = func(t[i] + h, sol[:, i] + h * k3)

        sol[:, i + 1] = sol[:, i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

    if np.size(f0) == 1:
        sol = sol.flatten()

    return t, sol


if __name__ == "__main__":
    func = lambda x, y: x**2 - 4 * y
    f0 = 1
    T = [0, 0.03]
    H = [0.03, 0.03 / 2, 0.03 / 4]

    labels = [
        "jednym kroku czasowym",
        "dwóch krokach czasowych",
        "czterech krokach czasowych",
    ]

    t = 0.03
    solution = 31 / 32 * np.exp(-4 * t) + 1 / 4 * t**2 - 1 / 8 * t + 1 / 32

    print(f"Rozwiązanie analityczne: {solution}\n")

    for i, h in enumerate(H):
        print(f"Rozwiązanie numeryczne w {labels[i]}:")
        print(f"Metoda Eulera: {euler_method(func, f0, T, h)[1][-1]}")
        print(f"Metoda Rungego-Kutty drugiego rzędu: {runge_kutta_2(func, f0, T, h)[1][-1]}")
        print(f"Metoda Rungego-Kutty czwartego rzędu: {runge_kutta_4(func, f0, T, h)[1][-1]}\n")
