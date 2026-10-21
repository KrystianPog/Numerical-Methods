from LinearEquations import LinearEquations
import numpy as np

if __name__ == "__main__": 
    matrix = np.matrix([
        [3.50, 2.77, -0.76, 1.80],
        [-1.80, 2.68, 3.44, -0.09],
        [0.27, 5.07, 6.90, 1.61],
        [1.71, 5.45, 2.68, 1.71],
    ])
    
    free_elements = np.matrix([
        [7.31],
        [4.23],
        [13.85],
        [11.55],
    ])

    LE = LinearEquations(matrix)

    print(f"Implemented solution:\n{(solution := LE.solve_equations(free_elements)).T}")
    print(f"Numpy solution:\n{np.linalg.solve(matrix,free_elements).T}")

    print(f"Implemented determinant:\n{LE.determinant()}")
    print(f"Numpy determinant:\n{np.linalg.det(matrix)}")

    print(f"Ax:\n{(LE.P@LE.L@LE.U@solution).T}")
    print(f"Original free elements:\n{free_elements.T}")