def trapezoid_integrate_nodes(func, func_min, func_max, number_of_nodes):
    h = (func_max - func_min) / number_of_nodes
    area = (
        h
        / 2
        * (
            func(func_min)
            + 2 * sum(func(func_min + i * h) for i in range(1, number_of_nodes))
            + func(func_max)
        )
    )

    return area


if __name__ == "__main__":
    a, b = 0, 1
    func = lambda t: 1 / (t ** (4 / 3) + 1)

    print(f"Ostateczny wynik: {trapezoid_integrate_nodes(func, a, b, 6)/3}")
