# lista 1 zadanie 2

def dokładność():
    machine_epsilon = 1

    while 1 + machine_epsilon != 1:
        machine_epsilon_last = machine_epsilon
        machine_epsilon = machine_epsilon / 2

    return machine_epsilon_last


if __name__ == '__main__':
    print(f'Dokładność maszynowa na tym komputerze to: {dokładność()}')