#!/usr/bin/env python3
"""
Reference constructions of Hadamard matrices (the KNOWN cases) — for baselines/examples.

  * Sylvester:   order 2^k, for any k >= 0.
  * Paley type I: order p+1, for a prime p ≡ 3 (mod 4).
  * Kronecker:   if H_a, H_b are Hadamard of orders a, b, then H_a ⊗ H_b has order a*b.

Together these already realize a great many orders (4, 8, 12, 16, 20, 24, ...). They do NOT
reach the open orders (668, 716, 892, ...) — that is the point of the bounty.

CLI:  python3 hadamard_constructions.py <order> [out.json]
Emits {"n": order, "H": [[+-1, ...], ...]} if a construction applies, else errors.
Verify with:  python3 check.py out.json
"""
import json
import sys


def sylvester(k: int):
    """Hadamard matrix of order 2^k."""
    H = [[1]]
    for _ in range(k):
        H = [row + row for row in H] + [row + [-x for x in row] for row in H]
    return H


def _is_prime(p: int) -> bool:
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def paley1(p: int):
    """Hadamard matrix of order p+1 (Paley type I), for prime p ≡ 3 (mod 4)."""
    if not _is_prime(p) or p % 4 != 3:
        raise ValueError(f"paley1 needs a prime p ≡ 3 (mod 4), got {p}")
    qr = {(x * x) % p for x in range(1, p)}   # nonzero quadratic residues

    def chi(a):
        a %= p
        if a == 0:
            return 0
        return 1 if a in qr else -1

    m = p + 1
    H = [[0] * m for _ in range(m)]
    # border
    H[0][0] = 1
    for j in range(1, m):
        H[0][j] = 1
        H[j][0] = -1
    # bottom-right p x p block = I_p + Q  (Q the skew Jacobsthal matrix)
    for i in range(p):
        for j in range(p):
            H[i + 1][j + 1] = (1 if i == j else 0) + chi(i - j)
    return H


def kron(A, B):
    """Kronecker product of two ±1 matrices."""
    a, b = len(A), len(B)
    out = [[0] * (a * b) for _ in range(a * b)]
    for i in range(a):
        for j in range(a):
            s = A[i][j]
            for r in range(b):
                for c in range(b):
                    out[i * b + r][j * b + c] = s * B[r][c]
    return out


def construct(n: int):
    """A Hadamard matrix of order n via the known constructions above, or None."""
    if n == 1:
        return [[1]]
    if n == 2:
        return sylvester(1)
    if n & (n - 1) == 0:                      # power of two
        return sylvester(n.bit_length() - 1)
    if n % 4 == 0 and _is_prime(n - 1) and (n - 1) % 4 == 3:
        return paley1(n - 1)
    # try n = 2 * (p+1) etc. via one Kronecker with H_2
    if n % 2 == 0:
        half = construct(n // 2)
        if half is not None:
            return kron(sylvester(1), half)
    return None


def main(argv):
    if len(argv) < 2:
        print("usage: python3 hadamard_constructions.py <order> [out.json]", file=sys.stderr)
        return 2
    n = int(argv[1])
    H = construct(n)
    if H is None:
        print(f"no bundled construction for order {n} "
              f"(known cases: 2^k, p+1 for prime p≡3 mod 4, and Kronecker products)",
              file=sys.stderr)
        return 1
    out = argv[2] if len(argv) > 2 else None
    payload = {"n": n, "H": H}
    if out:
        with open(out, "w") as f:
            json.dump(payload, f)
        print(f"wrote order-{n} Hadamard matrix to {out}")
    else:
        json.dump(payload, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
