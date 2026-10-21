import numpy as np
import matplotlib.pyplot as plt
from polynomial_methods import polynomial_interpolation
from sympy.abc import x


if __name__ == "__main__":
    h = np.array([0, 3, 6])
    rho = np.array([1.225, 0.905, 0.652])
    y = polynomial_interpolation(h, rho)

    plt.plot(
        np.linspace(0, 10, 100),
        [y.evalf(subs={x: _h}) for _h in np.linspace(0, 10, 100)],
        color="C0",
        label="dopasowanie interpolacyjne",
    )
    plt.scatter(h, rho, color="C1", label="dane")

    plt.title("Wykres zależności gęstości powietrza od wysokości", fontweight="bold")
    plt.xlabel(r"$h \, (km)$")
    plt.ylabel(r"$\rho \, \left( \frac{kg}{m^3} \right)$")
    plt.legend()
    plt.show()
