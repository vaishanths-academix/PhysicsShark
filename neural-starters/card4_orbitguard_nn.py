"""
AE 107 Shark Tank: Aero Edition
CARD 4 -- OrbitGuard   PHASE 2: NEURAL NETWORK           starter template
Difficulty: ** (surrogate + Monte Carlo)

Tracking data is never perfect. The debris position is uncertain:
1-sigma errors are 0.5 km radially and 1.5 km along-track (Gaussian).
The CubeSat team doesn't want ONE miss distance -- they want a PROBABILITY:

    "What is the chance the debris passes within 5 km? Within 1 km?"

A proper answer needs ~100,000 Monte Carlo samples. Each simulation takes
~10 ms, so that's ~15 minutes. Train a neural-network surrogate instead,
and PROVE it gives the right probabilities.

Deliver:
  1. A dataset of ~300 encounters with random tracking errors (+/- 3 sigma).
  2. A surrogate, with test error.
  3. P(miss < 5 km) and P(miss < 1 km) from 100k surrogate samples.
  4. Validation against ~1,000 direct simulations. Do the probabilities agree?
"""
import time
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

torch.manual_seed(0)
rng = np.random.default_rng(0)

# ----------------------------------------------------------------- givens
mu = 3.986004418e14
SIG_R, SIG_S = 0.5, 1.5          # km, 1-sigma tracking errors (radial, along-track)

# Both objects 45 minutes BEFORE the Phase 1 conjunction (t = 14.5 h)
sat_r = np.array([-3762274.8, -3576541.6, -4512472.4])
sat_v = np.array([6372.8104, -2586.4739, -3263.3179])
deb_r = np.array([-4138512.6, -2657012.4, -4810655.3])
deb_v = np.array([3664.7679, 3982.5609, -5352.3688])
y_epoch = np.concatenate([sat_r, sat_v, deb_r, deb_v])


def rhs(t, y):
    r1, r2 = y[0:3], y[6:9]
    return np.concatenate([y[3:6], -mu * r1 / np.linalg.norm(r1) ** 3,
                           y[9:12], -mu * r2 / np.linalg.norm(r2) ** 3])


def encounter(dr_km, ds_km):
    """Provided. Shift the debris by dr (radial, km) and ds (along-track, km),
    propagate 1.5 h, and return:
        miss distance [km],
        relative position at closest approach [km] (3-vector, debris - sat),
        relative velocity at closest approach [m/s] (3-vector)."""
    y = y_epoch.copy()
    r_hat = deb_r / np.linalg.norm(deb_r)
    s_hat = deb_v / np.linalg.norm(deb_v)
    y[6:9] = deb_r + 1e3 * (dr_km * r_hat + ds_km * s_hat)
    sol = solve_ivp(rhs, [0, 5400], y, method="DOP853", rtol=1e-11, atol=1e-6, dense_output=True)
    t = np.arange(0, 5401, 1.0)
    Y = sol.sol(t)
    i = np.argmin(np.linalg.norm(Y[0:3] - Y[6:9], axis=0))
    tf = np.linspace(max(0, t[i] - 1), t[i] + 1, 2001)
    Yf = sol.sol(tf)
    d = np.linalg.norm(Yf[0:3] - Yf[6:9], axis=0)
    j = np.argmin(d)
    return d[j] / 1000, (Yf[6:9, j] - Yf[0:3, j]) / 1000, Yf[9:12, j] - Yf[3:6, j]


print(f"Nominal miss distance: {encounter(0, 0)[0]:.3f} km")

try:
    # TODO 1: dataset. ~300 random (dr, ds), uniform within +/- 3 sigma.
    #         Time the simulations. Use inputs in units of sigma (dr/SIG_R, ds/SIG_S).

    # TODO 2: train a surrogate (2 -> 32 -> 32 -> 1) for the miss distance.

    # TODO 3: Monte Carlo. Z = torch.randn(100_000, 2) are tracking errors in
    #         sigmas. Estimate P(miss < 5 km) and P(miss < 1 km). Time it.

    # TODO 4: validate with ~1,000 DIRECT simulations at Gaussian random errors.
    #         Compare both probabilities. What is the statistical uncertainty
    #         of a probability estimated from 1,000 samples?

    # TODO 5: if one probability disagrees, figure out WHY and fix it.
    #         Plot the surrogate's miss distance over the (dr, ds) plane next to
    #         your training data. What shape is the true function near its minimum?

    # TODO 6: pitch numbers: probabilities, compute time saved, and how sure you are.
    raise NotImplementedError("the TODO list in the main section")
except NotImplementedError as e:
    print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * For a safety product, is it worse to over- or under-estimate risk?
#   * encounter() also returns the relative position. Could that help?
