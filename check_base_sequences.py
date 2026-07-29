#!/usr/bin/env python3
"""
Deterministic checker for BASE SEQUENCES BS(n+1, n).

A base sequence quadruple BS(n+1, n) is four ±1 sequences
    A, B  of length n+1,   C, D  of length n
whose nonperiodic autocorrelations cancel:
    N_A(s) + N_B(s) + N_C(s) + N_D(s) = 0   for every s >= 1,
where the nonperiodic autocorrelation of X (length L) is
    N_X(s) = sum_{i=0}^{L-1-s} X[i] * X[i+s].
Base sequences yield a Hadamard matrix of order 2(2n+1) (via T-sequences / Goethals-Seidel);
the Base Sequence Conjecture asserts BS(n+1, n) exists for every n.

Input JSON:
    {"n": 44, "A": [±1 x 45], "B": [±1 x 45], "C": [±1 x 44], "D": [±1 x 44]}
(each sequence may also be a '+'/'-' string).

Exit codes: 0 = VALID base sequences, 1 = INVALID, 2 = malformed.
"""
import json
import sys


def _seq(x, L, name):
    if isinstance(x, str):
        x = [1 if c == "+" else -1 if c == "-" else None for c in x]
    if not isinstance(x, list) or len(x) != L or any(v not in (1, -1) for v in x):
        raise ValueError(f"{name} must be {L} values of +-1")
    return x


def _autocorr(x, s):
    return sum(x[i] * x[i + s] for i in range(len(x) - s))


def validate(obj):
    if not isinstance(obj, dict) or "n" not in obj or not all(k in obj for k in "ABCD"):
        return (False, "input needs 'n' and 'A','B','C','D'")
    n = obj["n"]
    if not isinstance(n, int) or n < 1:
        return (False, "n must be a positive integer")
    try:
        A = _seq(obj["A"], n + 1, "A")
        B = _seq(obj["B"], n + 1, "B")
        C = _seq(obj["C"], n, "C")
        D = _seq(obj["D"], n, "D")
    except ValueError as e:
        return (False, str(e))
    for s in range(1, n + 1):
        total = _autocorr(A, s) + _autocorr(B, s) + _autocorr(C, s) + _autocorr(D, s)
        if total != 0:
            return (False, f"autocorrelation sum at shift s={s} is {total}, must be 0")
    return (True, f"valid base sequences BS({n+1},{n})  (→ Hadamard order {2*(2*n+1)})")


def main(argv):
    if len(argv) != 2:
        print("usage: python3 check_base_sequences.py <bs.json>", file=sys.stderr)
        return 2
    try:
        obj = json.load(open(argv[1]))
    except (OSError, json.JSONDecodeError) as e:
        print(f"malformed input: {e}", file=sys.stderr)
        return 2
    ok, msg = validate(obj)
    print(("VALID  " if ok else "INVALID  ") + msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
