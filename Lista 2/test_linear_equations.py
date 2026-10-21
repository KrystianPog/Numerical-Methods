from LinearEquations import LinearEquations
import numpy as np
import pytest


def test_solve_equations_without_lu_decomposition():
    pass


def test_solve_equations_with_lu_decomposition():
    pass


def test_lu_decomposition():
    pass


@pytest.mark.parametrize(
    "matrix, determinant",
    [
        (
            np.array(
                [
                    [1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 0, 1, 0],
                    [0, 0, 0, 0, 1],
                ]
            ),
            1,
        ),
        (
            np.array(
                [
                    [1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0],
                    [0, 0, 0, 1, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 0, 0, 1],
                ]
            ),
            -1,
        ),
        (
            np.array(
                [
                    [1, 0, 0, 0, 0],
                    [0, 0, 1, 0, 0],
                    [0, 0, 0, 1, 0],
                    [0, 1, 0, 0, 0],
                    [0, 0, 0, 0, 1],
                ]
            ),
            1,
        ),
        (
            np.array(
                [
                    [2, 0, 0, 0, 0],
                    [0, 0, 4, 0, 0],
                    [0, 0, 0, 3, 0],
                    [0, 5, 0, 0, 0],
                    [0, 0, 0, 0, 1],
                ]
            ),
            120,
        ),
    ],
)
def test_determinant(matrix, determinant):
    LE = LinearEquations(matrix)
    calculated_determinant = LE.determinant()

    assert calculated_determinant == determinant


def test_inverse():
    pass
