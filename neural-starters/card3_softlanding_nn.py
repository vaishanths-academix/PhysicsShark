"""
AE 107 Shark Tank: Aero Edition
CARD 3 -- SoftLanding Inc.   PHASE 2: NEURAL NETWORK     starter template
Difficulty: *** (physics-informed neural network, inverse problem)

Last season the club flew a 1.2 m parachute (catalog Cd = 1.5) and it still
cracked the payload bay. Their altimeter recorded the descent at 10 Hz
(card3_altimeter_log.csv, 40 s, noisy). Is the catalog Cd honest?

Train a PINN: a network h(t) that fits the altimeter data AND satisfies the
equation of motion, with Cd as a trainable parameter.

Deliver:
  1. The learned Cd, and how it evolved during training.
  2. A sanity check of that Cd by a completely different method.
  3. What it means for the customer: the real landing speed of their 1.2 m
     chute, and the chute size you now recommend.
"""
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

torch.manual_seed(0)

# ----------------------------------------------------------------- givens
g, rho = 9.81, 1.225
m = 2.0
D_flown = 1.2
A = np.pi * D_flown**2 / 4
Cd_catalog = 1.5
# The chute opened at 300 m while falling at 15 m/s (t = 0 in the log).

log = np.loadtxt("card3_altimeter_log.csv", delimiter=",", skiprows=1)
t_data, h_data = log[:, 0], log[:, 1]

try:
    # TODO 1: plot the log. Where is the information about Cd hiding?

    # TODO 2: SCALE. Work with tau = t / 40 and h / 300 so everything is O(1).
    #         Remember the chain rule when you convert derivatives back:
    #         dh/dt = (H/T) dh_n/dtau,  d2h/dt2 = (H/T^2) d2h_n/dtau2

    # TODO 3: the PINN.
    #   net: tau -> h_n   (use Tanh, not ReLU -- why?)
    #   log_Cd = nn.Parameter(torch.tensor(np.log(1.5)))   # exp() keeps Cd > 0
    #   loss = data misfit + lambda * (equation residual)^2 at collocation points
    #   Write the equation of motion with h positive UP. Divide the residual by g
    #   so it is dimensionless. Try lambda between 1e-3 and 1.
    #
    #   Derivatives with autograd:
    #     tau_c = torch.linspace(0, 1, 300).view(-1, 1).requires_grad_(True)
    #     h = net(tau_c)
    #     dh = torch.autograd.grad(h, tau_c, torch.ones_like(h), create_graph=True)[0]

    # TODO 4: train (Adam, ~20k iterations). Record Cd every few hundred steps.

    # TODO 5: check your Cd another way (e.g. fit the ODE directly with
    #         scipy.optimize.least_squares, or use the terminal speed from the
    #         slope of the log). Do they agree?

    # TODO 6: consequences -- real terminal speed of the 1.2 m chute, and the
    #         smallest chute that lands under 5 m/s with the REAL Cd.
    raise NotImplementedError("the TODO list in the main section")
except NotImplementedError as e:
    print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * If a plain curve fit also works, why bother with a PINN?
#   * Train on only the first 5 s of data. What happens to Cd? Why?
