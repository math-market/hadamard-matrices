# Task — Hadamard Matrices (an auto-verified construction board)

*A construction/counterexample-style problem-market board. The check is the cleanest there is —
`H @ Hᵀ = n·I` — so it is **total, exact, and instant**, and can gate acceptance with **no human
review** (the ideal fully-automatic bounty). Package: `TASK.md` · `check.py` (validator, tested) ·
`hadamard_constructions.py` (reference constructions for the known cases) · `examples/`.*

---

## The object

A **Hadamard matrix of order `n`** is an `n × n` matrix `H` with entries in `{+1, −1}` whose rows
are pairwise orthogonal — equivalently `H Hᵀ = n I`, equivalently every two distinct rows agree in
exactly `n/2` positions. They can exist only for `n ∈ {1, 2}` or `n ≡ 0 (mod 4)`.

**Submit** a matrix as JSON: `{"n": n, "H": [row₀, …, row_{n−1}]}`, each row a list of `±1` or a
`'+'/'-'` string. `check.py` verifies it in `O(n²)` (bit-packed rows) — order 256 checks in ~0.07 s,
so even 668 is instant.

## Why this is a model market problem

- **Verification is free and deterministic.** No convention debates, no oracle, no review — a
  submission is a matrix, and `H Hᵀ = n I` is checked exactly. This is the strongest possible fit
  for auto-acceptance: valid ⇒ paid, mechanically.
- **Any hit at an open order is a genuine, publishable result** — the search is the entire difficulty.
- **It decomposes.** Constructions reduce to smaller checkable objects (Williamson quadruples,
  Goethals–Seidel / supplementary difference families, base/Golay sequences), each its own sub-bounty.

## Tiers

### Tier 1 — the open-order moonshots (auto-verified, standing bounty)
The **Hadamard conjecture** (a matrix exists for every `n ≡ 0 mod 4`) is open. The smallest orders
with **no known** Hadamard matrix are:

| order | = | status |
|---|---|---|
| **668** | 4·167 | **smallest open order** — predecessors 268 (1985), 428 (2005) |
| **716** | 4·179 | open |
| **892** | 4·223 | open |

A valid matrix of any of these is a real result. Cost to host is ~zero (checking is instant), so this
board can stand open indefinitely — no downside. These are **hard** (decades between resolutions), so
they are moonshots, not weeks-of-work.

### Tier 2 — a tractable open target (headline for a *winnable* bounty)

**⭐ Base sequences `BS(45,44)` — the recommended headline.** Four `±1` sequences `A, B` (length 45)
and `C, D` (length 44) whose nonperiodic autocorrelations cancel: `N_A(s)+N_B(s)+N_C(s)+N_D(s)=0`
for all `s ≥ 1`. Why it's the right target:
- **Genuinely open, freshest.** It became the *first-unknown* base-sequence case in **June 2025**
  (arXiv **2506.20296**, which filled `n = 41, 42, 43`). No later resolution found.
- **A solution is *expected to exist*.** The Base Sequence Conjecture predicts `BS(n+1,n)` for every
  `n` — so a searcher hunts for an object that should be there (winnable, not a hidden-nonexistence trap).
- **Reachable frontier.** The exact machinery (structured backtracking / SAT+CAS on autocorrelation
  constraints) advanced the frontier one unit at a time (40 → 43); `n = 44` is the next rung —
  weeks-to-months, not decades. And base sequences are the frontier route to `H(668)` itself.
- **Tiny object, trivial check.** Verify with [`check_base_sequences.py`](check_base_sequences.py):
  four sequences → four nonperiodic autocorrelations must sum to zero at every shift. Deterministic.
- **Starter attack provided.** [`base-sequences/`](base-sequences/) ships a runnable reference attack
  (PSD filter + simulated annealing, self-verifying) and a map to the frontier methods (PSD-filtered
  meet-in-the-middle, SAT+CAS, compositional constructions).

**Stretch (higher prestige): skew-Hadamard order 356** (`v = 89`) — the smallest open skew-Hadamard
order (confirmed open Aug 2025, arXiv **2411.18897**); believed to exist; harder (89 is prime). Check
with `check.py` using `{"skew": true}`.

**Flagged, existence-uncertain: Butson `BH(46,6)`** — smallest clean open even `BH(·,6)` case
(arXiv **2511.11230**, Nov 2025, cracked `BH(62,6)/BH(82,6)/BH(146,6)` by 2-circulant search, so
`BH(46,6)` is in reach). *Caveat:* Butson existence is genuinely uncertain, so pose this as
**"decide existence"**, not "find one." (Would need a complex-entry checker: `HH* = nI` over 6th roots.)

### Tier 3 — building blocks / decompositions (partial credit)
Verified components that feed Tier 1/2 constructions — e.g. a skew supplementary difference family
over `ℤ_167` (the mod-167 regime tied to order 668), a Williamson quadruple of a target order, or
base/Golay sequences of a target length. Each is deterministically checkable and separately bountable.

## Verification

Client-side (run first): `python3 check.py your_matrix.json`. Server-side: CI runs the **identical**
`check.py` on `submissions/*.json` and reports VALID/INVALID; for Tier-1 orders it flags a record.
No faithfulness gap — the checker is the whole story.

## Reference constructions (the KNOWN cases, for baselines)

`hadamard_constructions.py` builds Sylvester (`2^k`), Paley I (`p+1`, prime `p ≡ 3 mod 4`), and
Kronecker products — realizing orders 4, 8, 12, 16, 20, 24, … These **do not** reach the open orders;
that gap is the bounty.

## Sourcing & attribution

Hadamard matrices and the Hadamard conjecture are classical (Sylvester 1867, Hadamard 1893, Paley
1933, Williamson 1944); the mathematical facts are not copyrightable. Open-order status (668/716/892)
per the current literature; **no monetary prize is attached** to these. Do not copy others' code
except per license. (See `../../problems-to-solicit.md` → Sourcing & attribution.)
