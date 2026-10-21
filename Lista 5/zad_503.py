import numpy as np
import matplotlib.pyplot as plt
from polynomial_methods import polynomial_interpolation
from sympy.abc import x


if __name__ == "__main__":
    Re = np.array([0.2, 2, 20, 200, 2000, 20000])
    cD = np.array([103, 13.9, 2.72, 0.8, 0.401, 0.433])

    y = polynomial_interpolation(Re, cD)

    plt.plot(
        np.linspace(0, 20_000, 1000),
        [y.evalf(subs={x: r}) for r in np.linspace(0, 20_000, 1000)],
        color="C0",
        label="dopasowanie interpolacji wielomianowej",
    )
    plt.scatter(Re, cD, color="C1", label="dane")
    plt.scatter(
        [5, 50, 5000],
        [y.evalf(subs={x: r}) for r in [5, 50, 5000]],
        color="C2",
        label=r"dopasowanie dla $Re = [5, 50, 5000]$",
    )

    plt.title("Zależność współczynnika oporu od liczby Reynoldsa", fontweight="bold")
    plt.xlabel(r"$Re$")
    plt.ylabel(r"$c_D$")
    plt.legend(loc="upper left")
    plt.show()

    print("Dopasowanie dla Re = [5, 50, 5000]:")
    print([y.evalf(subs={x: r}) for r in [5, 50, 5000]])
