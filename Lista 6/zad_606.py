import numpy as np


def central_derivative(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def forward_derivative(f, x, h):
    return (f(x + h) - f(x)) / h


if __name__ == "__main__":
    func1 = lambda x: x**3 - 2 * x
    func2 = lambda x: np.sin(x)
    func3 = lambda x: np.exp(x)

    Func = np.array([func1, func2, func3])
    H = np.array([0.1, 0.01, 0.001])
    X = np.array([1, np.pi / 3, 0])
    Func_X = np.array([1, 0.5, 1])

    for i, func in enumerate(Func):
        print(f"Dla funkcji f{i+1}:\n")
        for h in H:
            print(f"Dla h = {h}:")
            print(f"f'(x) - D_f1: {Func_X[i] - forward_derivative(func, X[i], h)}")
            print(f"f'(x) - D_c2: {Func_X[i] - central_derivative(func, X[i], h)}")
            print(
                f"f'(x) - D_c4: {Func_X[i] - (4*central_derivative(func, X[i], h) - central_derivative(func, X[i], 2*h))/3}\n"
            )
