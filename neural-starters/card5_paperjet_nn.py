"""
AE 107 Shark Tank: Aero Edition
CARD 5 -- Paper Jet Labs   PHASE 2: NEURAL NETWORK       starter template
Difficulty: ** (surrogate + autograd)

Kids don't throw at one speed. The box needs a label that works for everyone
from a gentle 3 m/s toss to a hard 10 m/s throw. Train a neural-network
surrogate of distance(angle, speed), then use it -- and its gradients -- to
design the label.

Deliver:
  1. A dataset of ~500 simulated throws (angle -20..60 deg, speed 3..10 m/s).
  2. A surrogate with test error.
  3. For each speed, the RANGE of angles that gets within 95 % of the best
     distance. Turn it into a one-line box label.
  4. Autograd sensitivities dD/dangle and dD/dspeed at a gentle (4 m/s) and a
     hard (8 m/s) throw. What should the box tell kids to focus on?
"""
import time
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

torch.manual_seed(0)
rng = np.random.default_rng(0)

# ----------------------------------------------------------------- Phase 1 simulator
g, rho = 9.81, 1.225
m, S, CL, CD, h0 = 0.005, 0.015, 0.6, 0.10, 1.8


def rhs(t, y):
    """TODO: paste your Phase 1 equations of motion here."""
    raise NotImplementedError("rhs()")


def ground(t, y):
    return y[1]


ground.terminal = True
ground.direction = -1


def distance(angle_deg, speed):
    th = np.radians(angle_deg)
    s = solve_ivp(rhs, [0, 60], [0, h0, speed * np.cos(th), speed * np.sin(th)],
                  events=ground, max_step=0.02, rtol=1e-7)
    return s.y[0, -1]


try:
    # TODO 1: dataset of ~500 random (angle, speed) throws. Time it.

    # TODO 2: normalize inputs (and output), split 80/20, train an MLP
    #         (2 -> 64 -> 64 -> 1, Tanh). Aim for test error of a few cm.

    # TODO 3: for each speed 3, 4, ..., 10 m/s, evaluate the surrogate on a fine
    #         angle grid and find the band of angles within 95 % of the best.

    # TODO 4: autograd sensitivities. Make angle and speed tensors with
    #         requires_grad=True, push them through YOUR normalization and the
    #         network, call .backward(), and read .grad. Units: m/deg, m per m/s.

    # TODO 5: try gradient ASCENT on the angle to find "the best angle" at 8 m/s.
    #         Where does it end up? Is "best angle" even a good question?

    # TODO 6: plots -- distance map (angle vs speed) with the 95 % band drawn,
    #         and your box label.
    raise NotImplementedError("the TODO list in the main section")
except NotImplementedError as e:
    print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * Your band may run right up to -20 deg. Is that physics or your data?
#   * How would you add your real flight-test throws to this product?
