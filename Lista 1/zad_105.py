# lista 1 zadanie 5

import numpy as np
import cProfile

def W(x):
    wektor = []

    for i in x:
        wektor.append(6*i**4 + 5*i**3 - 13*i**2 + i + 1)

    return wektor

x = np.arange(-10,10,0.0001)

cProfile.run('W(x)')