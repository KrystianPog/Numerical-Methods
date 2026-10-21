import numpy as np
import matplotlib.pyplot as plt
from polynomial_methods import Polynomial, polynomial_approximation


if __name__ == "__main__":
    T = [0, 21.1, 37.8, 54.4, 71.1, 87.8, 100]
    u = [1.79, 1.13, 0.696, 0.519, 0.338, 0.321, 0.296]

    qubic_fit = Polynomial(*polynomial_approximation(T, u, 3))

    plt.plot(
        np.linspace(0, 100, 1000),
        [qubic_fit.eval(x) for x in np.linspace(0, 100, 1000)],
        color="C0",
        label="approksymacja wielomianem trzeciego stopnia",
    )
    plt.scatter(T, u, color="C1", label="dane")
    plt.scatter(
        [10, 30, 60, 90],
        [qubic_fit.eval(x) for x in [10, 30, 60, 90]],
        color="C2",
        label=r"approksymacja dla $T = [10^\circ, 30^\circ, 60^\circ, 90^\circ]$",
    )

    plt.title("Zależność kinematycznej lepjości od temperatury", fontweight="bold")
    plt.xlabel(r"$T \, (^\circ C)$")
    plt.ylabel(r"$\mu_k \, \left( \frac{10^{-3} \, m^2}{s} \right)$")
    plt.legend()
    plt.show()

    print("Approksymacja dla T = [10, 30, 60, 90]:")
    print([qubic_fit.eval(x) for x in [10, 30, 60, 90]])
