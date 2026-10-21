from Zadanie_1 import FindZeros
import numpy as np


def energy(T):
    R = 8.31441
    T0 = 4.44418

    return -R * T * np.log(pow(T / T0, 2.5)) + 10**5


zeros = FindZeros(energy, lambda t: None, -273.5, 1000, 1e-10)

print(zeros.bisection()[0])
