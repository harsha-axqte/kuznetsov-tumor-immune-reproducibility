# model.py
import numpy as np

# Nominal Kuznetsov parameters (BCL1 lymphoma)
params = {
    "s": 1.3e4,
    "p": 0.1245,
    "g": 2.019e7,
    "m": 3.422e-10,
    "n": 1.101e-7,
    "a": 0.18,
    "b": 2.0e-9,
    "d": 0.0412
}


def kuznet_ode(t, y, p=params):
    E, T = y

    s = p["s"]
    p0 = p["p"]
    g = p["g"]
    m = p["m"]
    n = p["n"]
    a = p["a"]
    b = p["b"]
    d = p["d"]

    dE = s + (p0 * E * T) / (g + T) - m * E * T - d * E
    dT = a * T * (1 - b * T) - n * E * T

    return np.array([dE, dT])


def default_params():
    return params.copy()
