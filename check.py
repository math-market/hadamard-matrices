#!/usr/bin/env python3
"""
Deterministic checker for Hadamard matrices.

A Hadamard matrix of order n is an n x n matrix H with entries in {+1, -1} whose rows are
pairwise orthogonal, i.e.  H @ H^T = n * I.  (Equivalently every two distinct rows agree in
exactly n/2 positions.)  This is trivially, exactly verifiable.

Input JSON:
    {"n": 668, "H": [row_0, row_1, ..., row_{n-1}]}
each row is either
    - a list of n values, each +1 or -1, or
    - a string of n characters, each '+' or '-'.
Optional: {"skew": true} to additionally require H to be *skew-Hadamard*
    (H + H^T = 2I, i.e. H = I + S with S^T = -S).

Exit codes: 0 = VALID, 1 = INVALID (not Hadamard / not skew), 2 = malformed input.

Rows are bit-packed (+1 -> bit set), so orthogonality of rows i, j is
    popcount(row_i XOR row_j) == n/2,
making even order ~668 verify in well under a second.
"""
import json
import sys


def _popcount(x: int) -> int:
    try:
        return x.bit_count()          # Python 3.10+
    except AttributeError:
        return bin(x).count("1")


def _normalize_row(row, n):
    """Return a list of +-1 ints of length n, or raise ValueError."""
    if isinstance(row, str):
        if len(row) != n:
            raise ValueError("row length mismatch")
        out = []
        for c in row:
            if c == "+":
                out.append(1)
            elif c == "-":
                out.append(-1)
            else:
                raise ValueError(f"bad char {c!r} (use '+'/'-')")
        return out
    if isinstance(row, list):
        if len(row) != n:
            raise ValueError("row length mismatch")
        for v in row:
            if v not in (1, -1):
                raise ValueError(f"entry {v!r} is not +1 or -1")
        return row
    raise ValueError("row must be a list of +-1 or a '+'/'-' string")


def validate(obj):
    """Return (ok, message)."""
    if not isinstance(obj, dict) or "n" not in obj or "H" not in obj:
        return (False, "input needs 'n' and 'H'")
    n, H = obj["n"], obj["H"]
    if not isinstance(n, int) or n < 1:
        return (False, "n must be a positive integer")
    if not isinstance(H, list) or len(H) != n:
        return (False, f"H must have exactly n={n} rows (got {len(H) if isinstance(H,list) else '?'})")
    # necessary condition (a real matrix satisfies it; guard anyway)
    if n > 2 and n % 4 != 0:
        return (False, f"order {n} is not 1, 2, or a multiple of 4 — no Hadamard matrix can exist")

    try:
        rows = [_normalize_row(r, n) for r in H]
    except ValueError as e:
        return (False, f"row error: {e}")

    # bit-pack: bit k set iff entry k == +1
    packed = []
    for r in rows:
        b = 0
        for k, v in enumerate(r):
            if v == 1:
                b |= (1 << k)
        packed.append(b)

    half = n // 2
    if n >= 2 and n % 2 != 0:
        return (False, "orthogonality impossible for odd n > 1")
    for i in range(n):
        for j in range(i + 1, n):
            if _popcount(packed[i] ^ packed[j]) != half:
                return (False, f"rows {i} and {j} are not orthogonal "
                               f"(dot product = {n - 2*_popcount(packed[i] ^ packed[j])}, must be 0)")

    if obj.get("skew"):
        # skew-Hadamard: H[i][j] = -H[j][i] for i != j, and H[i][i] = +1
        for i in range(n):
            if rows[i][i] != 1:
                return (False, f"not skew: diagonal entry ({i},{i}) != +1")
            for j in range(i + 1, n):
                if rows[i][j] != -rows[j][i]:
                    return (False, f"not skew: H[{i}][{j}] != -H[{j}][{i}]")
        return (True, f"valid SKEW-Hadamard matrix of order {n}")

    return (True, f"valid Hadamard matrix of order {n}")


def main(argv):
    if len(argv) != 2:
        print("usage: python3 check.py <matrix.json>", file=sys.stderr)
        return 2
    try:
        with open(argv[1]) as f:
            obj = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"malformed input: {e}", file=sys.stderr)
        return 2
    ok, msg = validate(obj)
    print(("VALID  " if ok else "INVALID  ") + msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
