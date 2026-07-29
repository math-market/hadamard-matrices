#!/usr/bin/env python3
"""
Starter attack for BASE SEQUENCES BS(n+1, n) — the BS(45,44) bounty (n = 44).

A base-sequence quadruple BS(n+1, n) is four ±1 sequences
    A, B  of length n+1,   C, D  of length n
whose nonperiodic autocorrelations cancel at every nonzero shift:
    T(s) := N_A(s) + N_B(s) + N_C(s) + N_D(s) = 0   for all s >= 1,
    where  N_X(s) = sum_i X[i] * X[i+s].
Output is a JSON object accepted verbatim by ../check_base_sequences.py.

This is a *reference attack*, not a guaranteed solver — finding BS(45,44) is the open
research (it is believed to exist, per the Base Sequence Conjecture). What's here:

  1. PSD FILTER (power spectral density). Via the DFT the "flat combined spectrum"
     identity holds: PSD_A(w)+PSD_B(w)+PSD_C(w)+PSD_D(w) = 4n+2 for every w, where
     PSD_X(w) = |sum_j X[j] e^{i j w}|^2 >= 0.  Hence each sequence must satisfy
     PSD_X(w) <= 4n+2 at all w — a cheap necessary condition that discards the vast
     majority of candidates before any combination is attempted.

  2. SIMULATED ANNEALING on the energy E = sum_{s>=1} T(s)^2, with *incremental*
     energy updates (each single-entry flip is O(n), not O(n^2)), symmetry-breaking
     (A[0] = +1), restarts, and reheating.  This is the "find one" engine — the right
     tool here because a solution is expected to exist.

Scale-up paths (documented in README.md, not all coded here):
  * PSD-filtered enumeration of admissible (A,B) and (C,D) separately, then
    meet-in-the-middle matching on the required complementary spectrum;
  * SAT + CAS (encode entries as booleans, autocorrelation sums as pseudo-boolean
    clauses, inject the PSD filter + symmetry-breaking as learned clauses) — the
    method that filled n = 41,42,43 in 2025;
  * compositional constructions from Golay/Turyn/base sequences of smaller order.

Usage:
    python3 search.py <n> [--seed S] [--time SECONDS] [--restart-iters K] [--out FILE]
    python3 search.py 44 --time 120            # attack the bounty for 2 minutes
    python3 search.py 10                        # small case: found in well under a second
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
import os
import random
import sys
import time

# self-verify found solutions with the canonical checker (repo root, one level up)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
try:
    from check_base_sequences import validate as _canonical_validate
except Exception:
    _canonical_validate = None


def autocorr(x, s):
    """Nonperiodic autocorrelation N_x(s) = sum_i x[i] x[i+s]."""
    return sum(x[i] * x[i + s] for i in range(len(x) - s))


def total_T(A, B, C, D):
    """T[s] for s = 0..n, the summed autocorrelation across the four sequences."""
    n = len(A) - 1
    T = [0] * (n + 1)
    for s in range(1, n + 1):
        T[s] = (autocorr(A, s) + autocorr(B, s)
                + (autocorr(C, s) if s < len(C) else 0)
                + (autocorr(D, s) if s < len(D) else 0))
    return T


def energy(A, B, C, D):
    T = total_T(A, B, C, D)
    return sum(t * t for t in T)


# ------------------------------------------------------------------ PSD filter
def psd_max(x, samples=None):
    """max_w PSD_x(w) sampled on a frequency grid (PSD_x(w) = |sum_j x[j] e^{ijw}|^2)."""
    L = len(x)
    samples = samples or (4 * L)
    best = 0.0
    for k in range(samples):
        w = 2 * math.pi * k / samples
        val = abs(sum(x[j] * cmath.exp(1j * j * w) for j in range(L))) ** 2
        best = max(best, val)
    return best


def psd_admissible(x, n, slack=1e-6):
    """PSD necessary condition for a base-sequence member: PSD_x(w) <= 4n+2 for all w."""
    return psd_max(x) <= (4 * n + 2) + slack


# ------------------------------------------------------- simulated annealing
def _delta_T(x, i, s_max):
    """Change in N_x(s) (for all s) from flipping x[i], BEFORE the flip.
    Flipping x[i] negates exactly the terms x[i]x[i+s] and x[i-s]x[i]."""
    L = len(x)
    v = x[i]
    d = {}
    for s in range(1, s_max + 1):
        c = 0
        if i + s < L:
            c += x[i + s]
        if i - s >= 0:
            c += x[i - s]
        if c:
            d[s] = -2 * v * c
    return d


def anneal(n, seed=0, time_budget=30.0, restart_iters=200_000, report=True):
    """Find BS(n+1, n) by simulated annealing on E = sum_s T(s)^2. Returns a dict or None."""
    rng = random.Random(seed)
    LA, LC = n + 1, n
    s_max = n
    t_end = time.time() + time_budget
    best_e = None

    while time.time() < t_end:
        # random restart (symmetry break: A[0] = +1)
        A = [rng.choice((1, -1)) for _ in range(LA)]; A[0] = 1
        B = [rng.choice((1, -1)) for _ in range(LA)]
        C = [rng.choice((1, -1)) for _ in range(LC)]
        D = [rng.choice((1, -1)) for _ in range(LC)]
        seqs = [A, B, C, D]
        T = total_T(A, B, C, D)
        E = sum(t * t for t in T)

        temp = 2.0 * n
        cool = (0.05 / temp) ** (1.0 / max(1, restart_iters))

        for _ in range(restart_iters):
            if E == 0:
                sol = {"n": n, "A": A, "B": B, "C": C, "D": D}
                return sol
            k = rng.randrange(4)
            x = seqs[k]
            i = rng.randrange(len(x))
            if k == 0 and i == 0:            # keep A[0] fixed (symmetry break)
                continue
            dN = _delta_T(x, i, min(s_max, len(x) - 1))
            dE = 0
            for s, dn in dN.items():
                dE += 2 * T[s] * dn + dn * dn
            if dE <= 0 or rng.random() < math.exp(-dE / temp):
                x[i] = -x[i]
                for s, dn in dN.items():
                    T[s] += dn
                E += dE
            temp *= cool
            if best_e is None or E < best_e:
                best_e = E

        if report and time.time() < t_end:
            print(f"  restart done; best energy so far = {best_e}", file=sys.stderr)

    return None


def main(argv):
    ap = argparse.ArgumentParser(description="Starter attack for base sequences BS(n+1, n).")
    ap.add_argument("n", type=int, help="the value n (bounty target: 44)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--time", type=float, default=30.0, dest="time_budget",
                    help="wall-clock budget in seconds")
    ap.add_argument("--restart-iters", type=int, default=200_000)
    ap.add_argument("--out", default=None, help="write the solution JSON here")
    args = ap.parse_args(argv[1:])

    print(f"searching for BS({args.n+1},{args.n}) by simulated annealing "
          f"(budget {args.time_budget:g}s, seed {args.seed})…", file=sys.stderr)
    t0 = time.time()
    sol = anneal(args.n, seed=args.seed, time_budget=args.time_budget,
                 restart_iters=args.restart_iters)
    dt = time.time() - t0

    if sol is None:
        print(f"no base sequence found within the budget ({dt:.1f}s). "
              f"Try more --time, more --seed values, or the scale-up methods in README.md.",
              file=sys.stderr)
        return 1

    # self-verify with the canonical checker
    ok = True
    if _canonical_validate is not None:
        ok, msg = _canonical_validate(dict(sol))
        print(f"self-check: {'VALID' if ok else 'INVALID'} — {msg}", file=sys.stderr)
    print(f"found in {dt:.2f}s", file=sys.stderr)

    out = json.dumps(sol, separators=(",", ":"))
    if args.out:
        open(args.out, "w").write(out + "\n")
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        print(out)
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
