from Zadanie_1 import FindZeros
import numpy as np


def velocity(t):
    u = 2510
    M0 = 2.8 * 10**6
    m_dot = 13.3 * 10**3
    g = 9.81
    return u * np.log(M0 / (M0 - m_dot * t)) - g * t - 335


zeros = FindZeros(velocity, lambda t: None, 0, 100, 1e-10)

print(zeros.bisection()[0])
