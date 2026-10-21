import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt


if __name__ == "__main__":
    def _func():
        h = 0.1
        _y_table = [0.000000, 0.078348, 0.138910, 0.192916, 0.244981]
        return (2*(_y_table[3] - _y_table[1])/h - (_y_table[4] - _y_table[0])/(4*h))/3

    print(f"Aproksymacja: {_func()}")