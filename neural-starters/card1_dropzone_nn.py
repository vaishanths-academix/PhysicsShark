"""
AE 107 Shark Tank: Aero Edition
CARD 1 -- DropZone Drones   PHASE 2: NEURAL NETWORK      starter template
Difficulty: ** (hybrid physics + neural network)

The startup flew 80 test flights at different payloads and speeds and logged
the battery power (card1_flight_logs.csv). Your Phase 1 physics model does NOT
match them. Build a HYBRID model -- physics plus a small neural network that
learns what the physics is missing -- and use it to re-plan both the payload
AND the cruise speed.

Deliver:
  1. How wrong is the physics model on the logs? (percent, and where)
  2. A hybrid model, with its error on flights it never trained on.
  3. The best (payload, cruise speed) according to physics vs. the hybrid,
     and how much money the physics plan really makes.
"""
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

torch.manual_seed(0)

# ----------------------------------------------------------------- givens (from Phase 1)
g, rho = 9.81, 1.225
m_empty = 2.0
E_usable = 222.0 * 3600 * 0.80
A_total = 4 * np.pi * 0.38**2 / 4
FM, eta_motor, CdA = 0.65, 0.85, 0.05
T_max, thrust_margin = 70.0, 1.3
price_per_kg, R_city = 4.0, 15.0
P_MAX_PAYLOAD = T_max / (thrust_margin * g) - m_empty     # heaviest safe payload


def P_physics(m_total, V):
    """Your Phase 1 power model, generalized so cruise speed V is an input.
    Write it so it works on numpy arrays AND torch tensors (use ** 0.5, not np.sqrt)."""
    # TODO
    raise NotImplementedError("P_physics()")


# ----------------------------------------------------------------- data
logs = np.loadtxt("card1_flight_logs.csv", delimiter=",", skiprows=1)
payload, V, P_meas = logs[:, 0], logs[:, 1], logs[:, 2]

try:
    # TODO 1: compare P_physics with the logs. Print the range of percent errors.
    #         Plot error vs speed -- where is the physics wrong?

    # TODO 2: build tensors. Normalize the inputs (e.g. payload/3.5, V/18).
    #         Hold out ~20 % of the flights for testing (torch.randperm).

    # TODO 3: the hybrid model. Some options -- pick one and defend it:
    #         (a) P = P_physics * (1 + NN(payload, V))      multiplicative correction
    #         (b) P = P_physics + NN(payload, V)            additive correction
    #         (c) P = NN(payload, V)                        pure network (why risky with 80 points?)
    #         Train it with Adam. What loss makes sense when powers range 150-900 W?

    # TODO 4: report test error for physics-only vs hybrid.

    # TODO 5: re-plan. For speeds 4-20 m/s and payloads 0..P_MAX_PAYLOAD, compute
    #         one-way range (out loaded, back empty) and expected revenue
    #         (Phase 1 business model) with BOTH models. Find each optimum.
    #         Then judge the physics plan with the hybrid: what does it really earn?

    # TODO 6: plots -- parity plot (measured vs predicted) and a revenue map
    #         (payload on x, speed on y). Mark the edge of your training data.
    raise NotImplementedError("the TODO list in the main section")
except NotImplementedError as e:
    print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * Your logs only go up to 18 m/s. What if your optimum is at 19 m/s?
#   * Why might a hybrid beat a pure network with only 80 data points?
