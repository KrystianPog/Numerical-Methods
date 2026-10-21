import numpy as np
import matplotlib.pyplot as plt


def trapezoid_integrate_nodes(func, func_min, func_max, number_of_nodes, theta_0):
    h = (func_max - func_min) / number_of_nodes
    area = (
        h
        / 2
        * (
            func(theta_0, func_min)
            + 2
            * sum(func(theta_0, func_min + i * h) for i in range(1, number_of_nodes))
            + func(theta_0, func_max)
        )
    )

    return area


if __name__ == "__main__":
    func = lambda theta_0, theta: 1 / np.sqrt(
        1 - (((np.sin(theta_0 / 2)) ** 2) * ((np.sin(theta)) ** 2))
    )

    Theta_0 = [np.pi / 4, np.pi / 6, np.pi / 12]
    Degrees = [45, 30, 15]
    a, b = 0, np.pi / 2
    n = 6

    X = np.linspace(a, b, 1000)

    for i, theta_0 in enumerate(Theta_0):
        val = trapezoid_integrate_nodes(func, a, b, n, theta_0)
        print(f"Wartość funkcji h dla theta_0 = {Degrees[i]} stopni to {val}")

        h = func(theta_0, X)
        plt.plot(X, h, label=rf"{Degrees[i]}$^\circ$")

    print(f"Wartość funkcji h dla theta_0 = 0 stopni to {np.pi/2}")

    plt.title("Wykres funkcji podcałkowej", fontweight="bold")
    plt.xlabel(r"$\theta$")
    plt.ylabel(r"$h(\theta)$")

    plt.legend()
    plt.show()
