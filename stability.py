# stability.py
import numpy as np
from model import default_params


def jacobian(E, T, p):

    s = p["s"]
    p0 = p["p"]
    g = p["g"]
    m = p["m"]
    n = p["n"]
    a = p["a"]
    b = p["b"]
    d = p["d"]

    J11 = (p0*T)/(g+T) - m*T - d
    J12 = p0*E*g/(g+T)**2 - m*E
    J21 = -n*T
    J22 = a*(1-2*b*T) - n*E

    return np.array([[J11, J12],
                     [J21, J22]])


def eigenvalues(E, T):

    p = default_params()
    J = jacobian(E, T, p)

    eig = np.linalg.eigvals(J)

    return eig


if __name__ == "__main__":

    # Nominal equilibria (from paper)
    equilibria = {
        "A": (3.155e5, 0),
        "B": (2.3e5, 8e2),
        "C": (5e5, 1.2e4),
        "D": (3.2e4, 3.5e5)
    }

    for name, (E, T) in equilibria.items():
        eig = eigenvalues(E, T)
        print(f"{name}: eigenvalues = {eig}")
