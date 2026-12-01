"""
AE 107 Shark Tank: Aero Edition
CARD 6 -- RedPlanet Hoppers   PHASE 2: NEURAL NETWORK    starter template
Difficulty: *** (neural controller, trained through a simulation)

Your rotor is sized. Now it has to FLY: take off, climb to 5 m, and hover
there -- on a planet where nobody knows the air density to better than
+/- 15 %, with gusts. Train a neural-network controller by backpropagating
through a differentiable simulation, and beat the PD autopilot below.

Success = altitude within 5 m +/- 0.3 m for the whole time from t = 10 to 20 s.

Deliver:
  1. Success rate and energy of the PD baseline over 200 random flights.
  2. A trained neural policy, its success rate and energy on the SAME test.
  3. Altitude plots for ~20 test flights of each controller.
  4. An explanation of anything your network could NOT fix.
"""
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

torch.manual_seed(0)

# ----------------------------------------------------------------- vehicle (provided)
m, g, rho0, FM = 2.0, 3.71, 0.017, 0.5
D_rotor = 1.0
A = np.pi * D_rotor**2 / 4
T_MAX = 1.6 * m * g          # N, max thrust at nominal density
TAU = 0.15                   # s, rotor spin-up lag
CDA_BODY = 0.02              # m^2
Z_TARGET = 5.0
U_HOVER = m * g / T_MAX


def simulate(policy, B, dt=0.05, T_end=20.0, seed=None):
    """Provided. Differentiable batch of B flights.
    policy(z, vz, I) -> throttle in [0, 1], where I is the running integral of
    (Z_TARGET - z). Each flight gets a random density scale (0.85-1.15) and gusts.
    Returns: altitude history (steps, B), energy used (B,) in J, density scale (B,)."""
    gen = torch.Generator().manual_seed(seed) if seed is not None else None
    rs = 0.85 + 0.30 * torch.rand(B, generator=gen)
    ph = 2 * np.pi * torch.rand(B, 3, generator=gen)
    fr = torch.tensor([0.3, 0.7, 1.3])
    z = torch.zeros(B); vz = torch.zeros(B); T = torch.zeros(B)
    I = torch.zeros(B); E = torch.zeros(B)
    zs = []
    for k in range(int(T_end / dt)):
        t = k * dt
        u = policy(z, vz, I)
        T = T + (u * T_MAX * rs - T) / TAU * dt          # thrust ~ density at fixed rpm
        w = torch.sin(2 * np.pi * fr * t + ph).mean(dim=1)
        vr = vz - w
        a = (T - m * g - 0.5 * rho0 * rs * CDA_BODY * vr * vr.abs()) / m
        vz = vz + a * dt
        z = z + vz * dt
        on_ground = z < 0
        z = torch.where(on_ground, torch.zeros_like(z), z)
        vz = torch.where(on_ground, vz.clamp(min=0), vz)
        I = I + (Z_TARGET - z) * dt
        P = T.clamp(min=1e-6) ** 1.5 / torch.sqrt(2 * rho0 * rs * A) / FM
        E = E + P * dt
        zs.append(z)
    return torch.stack(zs), E, rs


def success_rate(policy, n=200, dt=0.02, seed=123):
    """Provided. Same 200 test flights for every controller (fixed seed), dt = 0.02 s."""
    with torch.no_grad():
        zs, E, _ = simulate(policy, n, dt=dt, seed=seed)
    tail = zs[int(10 / dt):]
    err = (tail - Z_TARGET).abs().max(dim=0).values
    return (err < 0.3).float().mean().item(), E.mean().item() / 1000, zs


# PD autopilot (the baseline to beat)
pd = lambda z, vz, I: (U_HOVER + 0.25 * (Z_TARGET - z) - 0.35 * vz).clamp(0, 1)

if __name__ == "__main__":
    s, E, _ = success_rate(pd)
    print(f"PD baseline: success {100 * s:.0f} %, energy {E:.2f} kJ")

    try:
        # TODO 1: a Policy(nn.Module) whose forward(z, vz, I) returns a throttle
        #         in [0, 1]. Normalize the inputs; squash the output (sigmoid).
        #         Start with ONLY z and vz as inputs.

        # TODO 2: training loop. Each iteration: simulate a batch (B ~ 128,
        #         dt = 0.05), build a loss from the altitude error after the
        #         climb (say t > 4 s) plus a small energy term, backward, clip
        #         gradients (torch.nn.utils.clip_grad_norm_), step. ~400 iterations.

        # TODO 3: test with success_rate(). Did you beat PD? Look at the flights
        #         that fail -- what do they have in common? (Hint: rs.)

        # TODO 4: give the policy more information and retrain. What does a
        #         controller need to know to cancel an error it can't measure?

        # TODO 5: plots -- 20 test flights per controller, target band shaded.
        raise NotImplementedError("the TODO list in the main section")
    except NotImplementedError as e:
        print(f"Not finished yet -- fill in {e}")

# THINK ABOUT (the Sharks will ask):
#   * You trained at dt = 0.05 s but test at 0.02 s. Why test differently?
#   * What does turning up the energy weight do to your controller?
