from LinearEquations import LinearEquations
import numpy as np

if __name__ == "__main__":
    matrix = np.matrix([
        [10.0, -2.0, -1.0, 2.0, 3.0, 1.0, -4.0, 7.0],
        [5.0, 11.0, 3.0, 10.0, -3.0, 3.0, 3.0, -4.0],
        [7.0, 12.0, 1.0, 5.0, 3.0, -12.0, 2.0, 3.0],
        [8.0, 7.0, -2.0, 1.0, 3.0, 2.0, 2.0, 4.0],
        [2.0, -15.0, -1.0, 1.0, 4.0, -1.0, 8.0, 3.0],
        [4.0, 2.0, 9.0, 1.0, 12.0, -1.0, 4.0, 1.0],
        [-1.0, 4.0, -7.0, -1.0, 1.0, 1.0, -1.0, -3.0],
        [-1.0, 3.0, 4.0, 1.0, 3.0, -4.0, 7.0, 6.0],
    ])

    free_elements = np.matrix([
        [0.0],
        [12.0],
        [-5.0],
        [3.0],
        [-25.0],
        [-26.0],
        [9.0],
        [-7.0],
    ])

    LE=LinearEquations(matrix)

    print(f"Implemented solution:\n{LE.solve_equations(free_elements).T}")
    print(f"Numpy solution:\n{np.linalg.solve(matrix,free_elements).T}")