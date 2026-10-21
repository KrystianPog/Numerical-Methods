# lista 1 zadanie 6

import numpy as np
import cProfile

def W(x):
    współczynniki = [6,5,-13,1,1]
    wektor = []

    for i in x:
        wynik = 0

        for j in współczynniki:
            wynik = wynik*i + j

        wektor.append(wynik)

    return wektor

x = np.arange(-10,10,0.0001)

cProfile.run('W(x)')