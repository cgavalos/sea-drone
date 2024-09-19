import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def test():
    m = 1
    g = 9.81
    desired_height = 1
    drag = 1

    p = -5
    i = -1

    def test_derivative(_, y):
        x, v, error_integral = y

        error = x - desired_height
        f = p * error + i * error_integral - m * g - drag * v * np.abs(v)
        a = f / m

        return [v, a, error]

    sol = solve_ivp(test_derivative, [0, 100], [0, 0, 0])

    plt.plot(sol.t, sol.y[0, :], sol.t, sol.y[1, :], sol.t, sol.y[2, :])
    plt.legend(['H', 'V', 'E'])
    plt.grid()
    plt.plot()
    plt.show()


if __name__ == '__main__':
    test()
