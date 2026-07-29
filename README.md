# Hadamard Matrices — a Math Market auto-verified construction board

Find a Hadamard matrix (an `n × n` `±1` matrix with `H Hᵀ = n I`) of an order where none is known.
The check is **total, exact, and instant**, so validity is decided mechanically — the checker
makes the reviewer's accept/reject a one-line call, and lets you confirm your own solution before
you submit.

- **The task:** [`TASK.md`](TASK.md) — the object, the tiers (open-order moonshots + a tractable target + building blocks).
- **The checker:** [`check.py`](check.py) — verifies `H Hᵀ = n I` (bit-packed; order 256 in ~0.07 s). Optional skew-Hadamard check.
- **The base-sequence checker:** [`check_base_sequences.py`](check_base_sequences.py) — for the tractable Tier-2 headline, `BS(45,44)` (open since Jun 2025, believed to exist).
- **▶ Starter attack for BS(45,44):** [`base-sequences/`](base-sequences/) — a runnable reference attack (PSD filter + simulated annealing, self-verifying) plus the map to the frontier methods. **Start here if you're working the base-sequences bounty.**
- **Reference constructions:** [`hadamard_constructions.py`](hadamard_constructions.py) — Sylvester / Paley / Kronecker, the *known* cases (they don't reach the open orders — that's the point).

## The bar to beat

The **Hadamard conjecture** (a matrix exists for every order `n ≡ 0 mod 4`) is open. The smallest
orders with **no known** matrix are **668, 716, 892**. A valid matrix of any of these is a genuine,
publishable result — and here it's confirmed in milliseconds.

## Working the BS(45,44) bounty? (the tractable, linked target)

`BS(45,44)` — four `±1` sequences whose autocorrelations cancel — is the **tractable decomposition**
that advances the hard order-668 problem, with its own bounty and its own checker. If you're here for
that:

1. **Read** [`base-sequences/README.md`](base-sequences/README.md) — the object, the methods, and where the frontier is.
2. **Run** [`base-sequences/search.py`](base-sequences/search.py) — a working PSD-filter + annealing attack (solves small cases; a scaffold for the real one).
3. **Check** your quadruple with [`check_base_sequences.py`](check_base_sequences.py) before submitting.

## Submit

Fork → add `submissions/<handle>.json` = `{"n": n, "H": [...]}` (rows are `±1` lists or `'+'/'-'`
strings) → open a PR. CI runs `check.py` and reports VALID/INVALID (flagging any open-order record).

```bash
python3 check.py submissions/your.json                 # VALID / INVALID, exact
python3 hadamard_constructions.py 20 | python3 -c 'import sys,json;open("/tmp/h.json","w").write(sys.stdin.read())' ; python3 check.py /tmp/h.json
```

## Why it's a model problem

Deterministic, instant verification with **no faithfulness gap** — the checker is the whole story.
Any hit at an open order is real mathematics. And it **decomposes**: constructions reduce to smaller
checkable objects (Williamson quadruples, supplementary difference families, base/Golay sequences),
each a separate partial-credit bounty. See [`TASK.md`](TASK.md).
