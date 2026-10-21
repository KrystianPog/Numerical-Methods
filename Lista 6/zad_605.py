import numpy as np


def legendre(t, m):
    p0 = 1.0
    p1 = t
    for k in range(1, m):
        p = ((2.0 * k + 1.0) * t * p1 - k * p0) / (1.0 + k)
        p0 = p1
        p1 = p
    dp = m * (p0 - t * p1) / (1.0 - t**2)
    return p, dp


def gaussNodes(m, tol=10e-9):
    A = np.zeros(m)
    x = np.zeros(m)

    if m % 2 == 0:
        nRoots = int(m / 2)
    else:
        nRoots = int((m - 1) / 2)

    for i in range(nRoots):
        t = np.cos(np.pi * (i + 0.75) / (m + 0.5))

        for _ in range(30):
            p, dp = legendre(t, m)
            dt = -p / dp
            t = t + dt
            if abs(dt) < tol:
                x[i] = t
                x[m - i - 1] = -t
                A[i] = 2.0 / (1.0 - t**2) / (dp**2)
                A[m - i - 1] = A[i]
                break
    return x, A


def gaussQuad(f, a, b, m):
    c1 = (b + a) / 2.0
    c2 = (b - a) / 2.0
    x, A = gaussNodes(m)
    sum = 0.0
    for i in range(len(x)):
        sum = sum + A[i] * f(c1 + c2 * x[i])
    return c2 * sum


if __name__ == "__main__":
    func = lambda x: np.log(x) / (x**2 - 2 * x + 2)
    a, b = 1, np.pi

    for n in [2, 3, 4]:
        integral_result = gaussQuad(func, a, b, n)
        print(f"Wynik całkowania dla {n} węzłów: {integral_result}")
