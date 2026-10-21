import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from zad_701 import runge_kutta_4


if __name__ == "__main__":
    Q = 2
    omega = 2 / 3
    A = [0.5, 0.5, 1.35]
    v0 = 0
    theta0 = [0.01, 0.3, 0.3]

    for i in range(np.size(A)):

        def func(t, y):
            return np.array(
                [y[1], A[i] * np.cos(omega * t) - 1 / Q * y[0] - np.sin(y[1])]
            )

        f0 = [theta0[i], v0]
        T = [0, 30]
        h = 0.01

        plt.figure(figsize=(12, 6))
        plt.suptitle(rf"$Q = {Q}$, $\hat\omega = {omega:.2f}$, $\hat A = {A[i]}$, $\hat v_0 = {v0}$, $\theta_0 = {theta0[i]}$")

        plt.subplot(121)

        t, y = runge_kutta_4(func, f0, T, h)
        plt.plot(t, y[1], label="własna implementacja")

        sol = solve_ivp(func, T, f0, method="RK45", t_eval=t)
        plt.plot(sol.t, sol.y[1], linestyle=(0, (5, 10)), label="funkcja biblioteczna")

        plt.title("Kąt odchylenia wahadła w zależności od czasu", fontweight="bold")
        plt.xlabel(r"$t$")
        plt.ylabel(r"$\theta(t)$")

        plt.legend(loc="upper left")

        plt.subplot(122)
        plt.plot(y[0], y[1], label="własna implementacja")
        plt.plot(sol.y[0], sol.y[1], linestyle=(0, (5, 10)), label="funkcja biblioteczna")

        plt.title("Trajektoria przestrzeni fazowej", fontweight="bold")
        plt.xlabel(r"$\theta$")
        plt.ylabel(r"$\hat{v}$")

        plt.legend(loc="upper left")

        plt.show()
