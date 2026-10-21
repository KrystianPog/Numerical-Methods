from Zadanie_1 import FindZeros
import matplotlib.pyplot as plt
import numpy as np


def funkcja(x):
    return np.cosh(x) * np.cos(x) - 1


def funkcja_pochodna(x):
    return np.cos(x) * np.sinh(x) - np.sin(x) * np.cosh(x)


Xs = np.linspace(4, 8, 10**4)
plt.plot(Xs, funkcja(Xs))
plt.show()

zeros = FindZeros(funkcja, funkcja_pochodna, 4, 5, 1e-10)

print(zeros.Newton()[0])
