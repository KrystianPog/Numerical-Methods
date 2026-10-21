import numpy as np
import matplotlib.pyplot as plt
from zad_701 import runge_kutta_4


if __name__ == "__main__":
    g = 9.81
    Alpha = [np.pi / 6, np.pi / 4]
    Degrees = ["30", "45"]
    V0 = [10, 20]

    plt.figure(figsize=(10, 5))
    plt.suptitle("Trajektoria rzutu ukośnego bez oporów powietrza", fontweight="bold")

    for i, v0 in enumerate(V0):
        plt.subplot(1, 2, i + 1)

        for j, alpha in enumerate(Alpha):

            def func1(t, y):
                return np.array([v0 * np.cos(alpha), v0 * np.sin(alpha) - g * t])

            f0 = [0, 0]
            T = [0, 2 * v0 * np.sin(alpha) / g]
            h = 0.01

            t, sol = runge_kutta_4(func1, f0, T, h)
            plt.plot(sol[0], sol[1], label=rf"$\alpha = {Degrees[j]}^\circ$")

        plt.title(rf"$v_0 = {v0} \, $" + r"$\frac{m}{s}$")
        plt.xlabel(r"$x$")
        plt.ylabel(r"$y$")
        plt.legend()

    plt.show()

    cw = 0.35
    rho = 1.2
    A = [10, 20]
    m = 10

    plt.figure(figsize=(10, 10))
    plt.suptitle("Trajektoria rzutu ukośnego z oporami powietrza", fontweight="bold")

    i = 1
    for a in A:
        for v0 in V0:
            plt.subplot(2, 2, i)

            for j, alpha in enumerate(Alpha):
                mi = cw * rho * a / (2 * m)
                f0 = [0, 0, v0 * np.cos(alpha), v0 * np.sin(alpha)]
                T = [0, 2 * v0 * np.sin(alpha) / g]
                h = 0.001

                def func2(t, y):
                    return np.array(
                        [
                            y[2],
                            y[3],
                            -mi * y[2] * np.sqrt(y[2] ** 2 + y[3] ** 2),
                            -g - mi * y[3] * np.sqrt(y[2] ** 2 + y[3] ** 2),
                        ]
                    )

                t, sol = runge_kutta_4(func2, f0, T, h)

                plt.plot(
                    sol[0, sol[1] >= 0],
                    sol[1, sol[1] >= 0],
                    label=rf"$\alpha = {Degrees[j]}^\circ$",
                )

            plt.title(rf"$v_0 = {v0} \, $" + r"$\frac{m}{s}$," + f"A = {a}" + r"$m^2$")
            if i > 2:
                plt.xlabel(r"$x$")
            plt.ylabel(r"$y$")
            plt.legend()

            i += 1

    plt.show()
