"""Discrete-time simulation of generation, a finite verification queue and reader bypass.

Arrivals per step are Poisson with mean Q(c) = A * c**(-eta). Each arrival is defective with
probability delta, tracked in expectation. Arrivals join a first-in first-out queue served at
capacity mu per step. An item that waits more than tau steps is released unverified.
"""
import numpy as np, sys

def run(c, A=100.0, eta=1.5, delta=0.1, mu=200, tau=5, steps=4000, burn=500, seed=0):
    rng = np.random.default_rng(seed)
    q = np.zeros(tau + 1)            # q[a] = items of age a waiting
    arrived = served = released = 0.0
    for t in range(steps):
        arr = rng.poisson(A * c ** (-eta))
        # age everything by one step, release those exceeding tau
        out = q[tau]
        q = np.concatenate(([0.0], q[:tau]))
        q[0] = arr
        # serve oldest first
        cap = mu
        s = 0.0
        for a in range(tau, -1, -1):
            take = min(q[a], cap)
            q[a] -= take; cap -= take; s += take
        if t >= burn:
            arrived += arr; served += s; released += out
    n = steps - burn
    return arrived / n, served / n, released / n

if __name__ == "__main__":
    print("c, arrivals/step, screened fraction, unscreened defects/step, unscreened share")
    for c in (1.0, 0.7, 0.5, 0.35, 0.25, 0.125, 0.0625):
        res = np.mean([run(c, seed=s) for s in range(5)], axis=0)
        a, s, r = res
        print(f"{c:.4f} {a:8.1f} {s/a:6.3f} {0.1*r:8.2f} {r/a:6.3f}")
