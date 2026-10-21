import numpy as np
from LinearEquations import LinearEquations

if __name__ == "__main__":      
    matrix = np.matrix([
        [0.0, 0.0, 2.0, 1.0, 2.0],
        [0.0, 1.0, 0.0, 2.0, -1.0],
        [1.0, 2.0, 0.0, -2.0, 0.0],
        [0.0, 0.0, 0.0, -1.0, 1.0],
        [0.0, 1.0, -1.0, 1.0, -1.0],
        ])

    free_elements = np.matrix([
        [1.0],
        [1.0],
        [-4.0],
        [-2.0],
        [-1.0],
        ])

    LE = LinearEquations(matrix)

    print(f"Implemented solution:\n{LE.solve_equations(free_elements).T}")
    print(f"Numpy solution:\n{np.linalg.solve(matrix,free_elements).T}")