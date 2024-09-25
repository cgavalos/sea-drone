import numpy as np


def check_input(density, h, r1, r2):
    assert density > 0
    assert h > 0
    assert r1 < r2
    assert r1 >= 0
    assert r2 > 0


def mass(density, h, r1, r2):
    check_input(density, h, r1, r2)
    return density * h * np.pi * (r2 ** 2 - r1 ** 2)


def inertia_h(density, h, r1, r2):
    check_input(density, h, r1, r2)
    return np.pi * density * h / 2 * (r2 ** 4 - r1 ** 4)


def inertia_r(density, h, r1, r2):
    check_input(density, h, r1, r2)
    return np.pi * density * h / 12 * (3 * (r2 ** 4 - r1 ** 4) + h ** 2 * (r2 ** 2 - r1 ** 2))


def vertical(density, h, r1, r2):
    r = inertia_r(density, h, r1, r2)
    h = inertia_h(density, h, r1, r2)
    return np.array([
        r, 0, 0,
        0, r, 0,
        0, 0, h
    ]).reshape(3, 3)


def horizontal(density, h, r1, r2):
    r = inertia_r(density, h, r1, r2)
    h = inertia_h(density, h, r1, r2)
    return np.array([
        h, 0, 0,
        0, r, 0,
        0, 0, r
    ]).reshape(3, 3)
