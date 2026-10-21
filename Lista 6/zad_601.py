import numpy as np


def trapezoid_integrate(f_x, x):
    area = 0

    for i in range(0, np.size(x)-1):
        h = x[i+1] - x[i]
        area += 0.5 * h * (f_x[i] + f_x[i+1])

    return area

if __name__ == "__main__":
    v = np.array([0, 1.0, 1.8, 2.4, 3.5, 4.4, 5.1, 6.0])
    P = np.array([0, 4.7, 12.2, 19.0, 31.8, 40.1, 43.8, 43.2])

    v2 = 6
    v1 = 1
    m = 2000

    f_v = v[1:]/P[1:]

    print("Czas potrzebny do rozpędzenia samochodu z 1 m/s do 6 m/s wynosi:")
    print(f"Własna implementacja: {m*trapezoid_integrate(f_v, v[1:])} s")
    print(f"Funkcja wbudowana: {m*np.trapz(f_v, v[1:])} s")