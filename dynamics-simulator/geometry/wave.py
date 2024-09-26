import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import fsolve


def theta(x, a, b):
    def x_func(theta_v):
        return a * theta_v - b * np.sin(theta_v) - x * a / b

    return fsolve(x_func, np.array([x]))


def height(x, a_b):
    assert a_b > 1
    b = 1
    a = a_b

    theta_v = theta(x, a, b)
    y_v = a - b * np.cos(theta_v)
    x1 = a + b
    x2 = a - b
    l = min(x1, x2)
    h = max(x1, x2)

    return -((y_v - l) / (h - l) * 2 - 1)


def slope(x, a_b):
    assert a_b > 1
    b = 1
    a = a_b
    theta_v = theta(x, a, b)
    return np.sin(theta_v) / (a_b - np.cos(theta_v)) * -a


def gradient(dy_dx):
    arr = np.reshape(dy_dx, (-1, 1))
    length = np.sqrt(1 + np.square(arr))
    ones = np.ones_like(arr)
    return np.concatenate([-arr / length, ones / length], axis=1)


if __name__ == '__main__':
    a_bv = 1.25
    x_v = np.linspace(-2 * np.pi, 2 * np.pi, 1000)
    plt.plot(x_v, [height(v, a_bv) for v in x_v])
    plt.plot(x_v, [slope(v, a_bv) for v in x_v])
    plt.grid()
    plt.legend(['Height', 'Slope'])
    plt.show()
