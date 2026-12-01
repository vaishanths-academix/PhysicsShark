"""
AE 107 Shark Tank: Aero Edition
CARD 2 -- BalloonBet   PHASE 2: NEURAL NETWORK           starter template
Difficulty: * (surrogate model)

The STEM program wants to fly heavier cameras. Each simulation takes a fraction
of a second -- fine for one balloon, too slow to explore every design live in
front of investors. Train a neural-network SURROGATE of your simulator.

Design question from the customer:
    "What is the HEAVIEST payload we can fly that still bursts above 30 km
     and finishes the ascent within 100 minutes (so we can chase it)?
     How much helium do we need?"

Deliver:
  1. A dataset of ~250 simulations over helium 0.4-1.2 kg, payload 0.5-3.5 kg.
  2. A surrogate (helium, payload) -> (burst altitude, ascent time), with
     parity plots and test error.
  3. The answer to the design question, CHECKED with one direct simulation.
"""
import time
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

torch.manual_seed(0)
rng = np.random.default_rng(0)

# ----------------------------------------------------------------- Phase 1 physics
g, R_air, R_he = 9.81, 287.05, 2077.1
m_balloon, D_burst, Cd = 1.2, 8.6, 0.30


def isa(h):
    """Standard atmosphere, 0-47 km (provided)."""
    h = np.clip(h, 0.0, 47000.0)
    if h <= 11000:
        T = 288.15 - 0.0065 * h; p = 101325 * (T / 288.15) ** (g / (0.0065 * R_air))
    elif h <= 20000:
        T = 216.65; p = 22632.1 * np.exp(-g * (h - 11000) / (R_air * T))
    elif h <= 32000:
        T = 216.65 + 0.001 * (h - 20000); p = 5474.89 * (T / 216.65) ** (-g / (0.001 * R_air))
    else:
        T = 228.65 + 0.0028 * (h - 32000); p = 868.019 * (T / 228.65) ** (-g / (0.0028 * R_air))
    return T, p, p / (R_air * T)


def simulate(m_he, m_pay):
    """TODO: turn your Phase 1 simulation into a function.
    Return (burst altitude [km], ascent time [min]),
    or None if the balloon never lifts off (or never bursts)."""
    raise NotImplementedError("simulate()")


try:
    # TODO 1: dataset. Draw ~250 random (m_he, m_pay) pairs, simulate each,
    #         and keep track of the ones that return None. Time it.
    #         Save the results (np.savez) so you don't have to re-run.

    # TODO 2: what will you do with the runs that never lifted off?

    # TODO 3: normalize inputs and outputs, split 80/20, train an MLP
    #         (2 -> 32 -> 32 -> 2 is plenty). Look at the test error of each
    #         output separately. Is one of them much worse? Why?
    #         (Hint: plot ascent time against helium mass.)

    # TODO 4: evaluate the surrogate on a fine grid (e.g. 160 x 300 designs),
    #         apply the constraints, and find the heaviest feasible payload.
    #         Time the grid evaluation.

    # TODO 5: run ONE direct simulation of your chosen design. Does it agree?

    # TODO 6: plots -- parity plots and a design map (helium vs payload) with
    #         the 30 km and 100 min boundaries drawn as contours.
    raise NotImplementedError("the TODO list in the main section")
except NotImplementedError as e:
    print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * Look at your design map. Does burst altitude depend on payload? Why (not)?
#   * Where is your surrogate least trustworthy?
