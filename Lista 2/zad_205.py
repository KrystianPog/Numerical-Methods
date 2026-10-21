from LinearEquations import LinearEquations
import numpy as np

def get_fourth_degree_vector(x):
    return [1.0, x, x**2, x**3, x**4]

if __name__ == "__main__":
    points = np.array([[0.0, -1.0], [1.0, 1.0], [3.0, 3.0], [5.0, 2.0], [6.0, -2.0]])

    matrix = np.matrix([get_fourth_degree_vector(x) for x in points[:,0]])

    free_elements = np.matrix([[points[i,1]] for i in range(len(points))])

    LE = LinearEquations(matrix)

    print('Implemented solution:')
    for index,a in enumerate(LE.solve_equations(free_elements)):
        print(f'a_{index} = {a[0,0]}')

    print('Numpy solution:')
    for index,a in enumerate(np.linalg.solve(matrix,free_elements)):
        print(f'a_{index} = {a[0,0]}')