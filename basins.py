# basins.py
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from model import kuznet_ode, default_params


p = default_params()


def simulate(y0, tmax=200):

    sol = solve_ivp(
        kuznet_ode,
        [0, tmax],
        y0,
        args=(p,),
        rtol=1e-8,
        atol=1e-10
    )

    return sol.y[:, -1]


def classify(final_state):

    E, T = final_state

    # Dormant vs Escape (rough thresholds)
    if T < 1e4:
        return 0   # Control (B)
    else:
        return 1   # Escape (D)


def compute_basins():

    E_vals = np.linspace(0, 6e5, 150)
    T_vals = np.linspace(0, 4e5, 150)

    basin = np.zeros((len(E_vals), len(T_vals)))

    for i, E0 in enumerate(E_vals):
        for j, T0 in enumerate(T_vals):

            y_end = simulate([E0, T0])
            basin[i, j] = classify(y_end)

    return E_vals, T_vals, basin


def plot_basins(E, T, B):

    plt.figure(figsize=(8,6))

    plt.contourf(T, E, B, levels=[-0.5,0.5,1.5])

    plt.xlabel("Tumor T")
    plt.ylabel("Effector E")
    plt.title("Basins of Attraction")

    plt.colorbar(label="0=Control, 1=Escape")

    plt.show()


if __name__ == "__main__":

    E, T, B = compute_basins()
    plot_basins(E, T, B)
