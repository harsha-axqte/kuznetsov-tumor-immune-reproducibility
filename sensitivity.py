# sensitivity.py
import numpy as np
from scipy.integrate import solve_ivp

from model import kuznet_ode, default_params


def run_sim(p):

    y0 = [3e5, 5e5]

    sol = solve_ivp(
        kuznet_ode,
        [0,200],
        y0,
        args=(p,),
        rtol=1e-8
    )

    return sol.y[:, -1]


def sweep(param, frac=0.15):

    base = default_params()

    base_val = base[param]

    values = [
        base_val*(1-frac),
        base_val,
        base_val*(1+frac)
    ]

    print(f"\nSensitivity on {param}")

    for v in values:

        p = base.copy()
        p[param] = v

        E, T = run_sim(p)

        state = "Control" if T < 1e4 else "Escape"

        print(f"{param}={v:.3e}  →  T={T:.3e}  ({state})")


if __name__ == "__main__":

    for par in ["p", "d", "n"]:
        sweep(par)
