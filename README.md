# Hadamard Matrices — a Math Market auto-verified construction board

Find a Hadamard matrix (an `n × n` `±1` matrix with `H Hᵀ = n I`) of an order where none is known.
The check is **total, exact, and instant**, so this is the purest kind of market task: a submission
is a matrix, and validity is decided mechanically — **valid ⇒ paid, no human review**.

- **The task:** [`TASK.md`](TASK.md) — the object, the tiers (open-order moonshots + a tractable target + building blocks).
- **The checker:** [`check.py`](check.py) — verifies `H Hᵀ = n I` (bit-packed; order 256 in ~0.07 s). Optional skew-Hadamard check.
- **The base-sequence checker:** [`check_base_sequences.py`](check_base_sequences.py) — for the tractable Tier-2 headline, `BS(45,44)` (open since Jun 2025, believed to exist).
- **Reference constructions:** [`hadamard_constructions.py`](hadamard_constructions.py) — Sylvester / Paley / Kronecker, the *known* cases (they don't reach the open orders — that's the point).

## The bar to beat

The **Hadamard conjecture** (a matrix exists for every order `n ≡ 0 mod 4`) is open. The smallest
orders with **no known** matrix are **668, 716, 892**. A valid matrix of any of these is a genuine,
publishable result — and here it's confirmed in milliseconds.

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
