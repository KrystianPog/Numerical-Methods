import numpy as np
import matplotlib.pyplot as plt
from polynomial_methods import Polynomial, polynomial_approximation


if __name__ == "__main__":
    x_data = [1.0, 2.5, 3.5, 4.0, 1.1, 1.8, 2.2, 3.7]
    y_data = [6.008, 15.722, 27.13, 33.772, 5.257, 9.549, 11.098, 28.828]

    square_fit = Polynomial(*polynomial_approximation(x_data, y_data, 3))
    linear_fit = Polynomial(*polynomial_approximation(x_data, y_data, 1))
    plt.plot(
        np.linspace(0, 4, 1000),
        [square_fit.eval(x) for x in np.linspace(0, 4, 1000)],
        color="C0",
        label="approksymacja kwadratowa",
    )
    plt.plot(
        np.linspace(0, 4, 1000),
        [linear_fit.eval(x) for x in np.linspace(0, 4, 1000)],
        color="C1",
        label="approksymacja liniowa",
    )
    plt.scatter(x_data, y_data, color="C2", label="dane")

    plt.title("Dopasowanie funkcji liniowej i kwadratowej do danych", fontweight="bold")
    plt.xlabel(r"$x$")
    plt.ylabel(r"$y$")
    plt.legend()
    plt.show()

    print("Odchylenie standardowe dla dopasowania funkcją kwadratową:")
    print(np.std((np.array([square_fit.eval(x) for x in x_data]) - y_data)))

    print("\nOdchylenie standardowe dla dopasowania funkcją liniową:")
    print(np.std((np.array([linear_fit.eval(x) for x in x_data]) - y_data)))
