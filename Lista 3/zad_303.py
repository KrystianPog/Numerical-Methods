import numpy as np
import cProfile
from LinearEquations import LinearEquations
from zad_302 import special_matrix, special_free_elements

if __name__ == "__main__":
    matrix = special_matrix(20)

    free_elements = special_free_elements(20)

    LE = LinearEquations(matrix)

    print(f"Implemented solution:\n{LE.solve_equations(free_elements).T}")
    print(f"Numpy solution:\n{np.linalg.solve(matrix, free_elements).T}")

    cProfile.run("LE.solve_equations(free_elements).T")
