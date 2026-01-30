# Reproducibility Package
Kuznetsov Tumor–Immune Model

This repository reproduces the numerical results of:

"Bistability and Transient Control in Tumor–Immune Dynamics"

## Requirements

Python ≥ 3.9

Install:

pip install -r requirements.txt


## Files

model.py
    ODE system and parameters

stability.py
    Jacobian and eigenvalue analysis

basins.py
    Phase portrait and basin computation

sensitivity.py
    ±15% robustness analysis


## Usage

### Stability

python stability.py


### Basins

python basins.py


### Sensitivity

python sensitivity.py


## Numerical Methods

Integration: adaptive Runge–Kutta (RK45)
Tolerance: rtol=1e-8, atol=1e-10
Timespan: 0–200 days


## Reproducibility

All figures and stability results in the paper
can be regenerated using these scripts.
