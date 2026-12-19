"""Coupled epistemic-ecological system with generation cost c as a slowly varying parameter.

Q(c) = A c^-eta artifacts per unit time; verification capacity mu(P) = mu0/(1+nu P);
unverified flow u = max(0, Q - mu(P)); defect flow g = delta u;
pollution  dP/dt = g - h(P),  h(P) = R0/(1+psi P) + d P;
ecological stock  dr/dt = rho r (1 - r/K) - eps Q(c).
"""
import numpy as np
from scipy.integrate import solve_ivp
A, eta, mu0, delta = 100.0, 1.5, 200.0, 0.1
R0, psi, d = 10.0, 0.1, 0.5
rho, K, eps = 0.5, 100.0, 0.04

def Q(c): return A * c ** (-eta)
def inv_Q(q): return (A / q) ** (1 / eta)

def F(P, c, nu):
    return delta * max(0.0, Q(c) - mu0 / (1 + nu * P)) - (R0 / (1 + psi * P) + d * P)

def stable_states(c, nu, Pmax=200.0, n=40001):
    """Stable equilibria of dP/dt = F(P) on [0, Pmax]: P=0 if F(0)<0, and downward zero crossings."""
    grid = np.linspace(0.0, Pmax, n)
    vals = np.array([F(P, c, nu) for P in grid])
    out = [0.0] if vals[0] < 0 else []
    for i in range(n - 1):
        if vals[i] > 0 >= vals[i + 1]:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                if F(mid, c, nu) > 0: lo = mid
                else: hi = mid
            out.append(0.5 * (lo + hi))
    return out

def follow(cs, nu, P0):
    """Quasi-static path: remain on the current branch while it exists, else jump to the nearest stable state."""
    P, path = P0, []
    for c in cs:
        st = stable_states(c, nu)
        P = min(st, key=lambda x: abs(x - P)) if st else P
        path.append(P)
    return np.array(path)

if __name__ == "__main__":
    a = np.sqrt(R0 * psi / d); hmin = d / psi * (2 * a - 1)
    print("a", a, "hmin", hmin)
    print("capacity threshold c_k", inv_Q(mu0))
    print("bistability onset (nu=0) c", inv_Q(mu0 + hmin / delta), " clean state lost c", inv_Q(mu0 + R0 / delta))
    print("ecological threshold c_e", inv_Q(rho * K / 4 / eps), " a*", rho * K / 4 / eps)
    for nu in (0.0, 0.02):
        down = np.linspace(0.70, 0.40, 601)
        pd = follow(down, nu, 0.0)
        jd = down[np.argmax(pd > 1.0)] if (pd > 1).any() else None
        pu = follow(down[::-1], nu, pd[-1])
        ju = down[::-1][np.argmax(pu < 1.0)] if (pu < 1).any() else None
        print("nu", nu, "polluted when falling at c =", jd, "; clean again when rising at c =", ju, "; P at c=0.40:", pd[-1])
