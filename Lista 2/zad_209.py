from LinearEquations import LinearEquations
import numpy as np

if __name__ == "__main__":
    matrix = np.matrix([
        [1.0, 3.0, -9.0, 6.0, 4.0],
        [2.0, -1.0, 6.0, 7.0, 1.0],
        [3.0, 2.0, -3.0, 15.0, 5.0],
        [8.0, -1.0, 1.0, 4.0, 2.0],
        [11.0, 1.0, -2.0, 18.0, 7.0],
                ])

    LE = LinearEquations(matrix)

    print(LE.inverse())
    print(LE.determinant())