from LinearEquations import LinearEquations
import numpy as np

if __name__ == "__main__":
    matrix = np.matrix([
                [2.0, -1.0, 0.0, 0.0, 0.0, 0.0],
                [-1.0, 2.0, -1.0, 0.0, 0.0, 0.0],
                [0.0, -1.0, 2.0, -1.0, 0.0, 0.0],
                [0.0, 0.0, -1.0, 2.0, -1.0, 0.0],
                [0.0, 0.0, 0.0, -1.0, 2.0, -1.0],
                [0.0, 0.0, 0.0, 0.0, -1.0, 5.0]
                ])

    LE = LinearEquations(matrix)

    print(f"Implemented inverse:\n{LE.inverse()}")
    print(f"Numpy inverse:\n{np.linalg.inv(matrix)}")