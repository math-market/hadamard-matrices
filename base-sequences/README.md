# Base sequences BS(45,44) — starter attack

Reference attack for the **BS(45,44)** bounty (part of the *Hadamard order 668* decomposition).
This is a *scaffold*, not a solver — finding BS(45,44) is the open research (it is believed to
exist). It gives you a correct framework, a working method on small cases, and the map to the
techniques that actually reach the frontier.

- **`search.py`** — PSD filter + simulated annealing (incremental energy), self-verifying against
  the task's canonical checker `../check_base_sequences.py`.

## The object

Four ±1 sequences `A, B` (length 45) and `C, D` (length 44) with
`N_A(s)+N_B(s)+N_C(s)+N_D(s) = 0` for every shift `s ≥ 1`, where `N_X(s) = Σ_i X[i]·X[i+s]`.
BS(45,44) yields a Hadamard matrix of order `2(2·44+1) = 178`… and, more to the point, base
sequences are the frontier route toward **H(668)**.

## Run it

```bash
python3 search.py 10                 # small case: solved in seconds, self-checks VALID
python3 search.py 44 --time 120      # attack the bounty (annealing; unlikely to suffice alone)
python3 search.py 44 --seed 7 --out sol.json && python3 ../check_base_sequences.py sol.json
```

`search.py <n>` prints a JSON quadruple (accepted verbatim by the checker) or reports failure.

## What's implemented, and how far it gets

1. **PSD filter.** By the DFT, base sequences satisfy a *flat combined spectrum*:
   `Σ_X PSD_X(ω) = 4n+2` for all ω, with `PSD_X(ω) = |Σ_j X[j] e^{ijω}|² ≥ 0`. So each member
   must obey `PSD_X(ω) ≤ 4n+2` — a cheap necessary condition (`psd_admissible`) that discards
   almost all candidates before combination.
2. **Simulated annealing** on `E = Σ_{s≥1} T(s)²` with **incremental** updates (each ±1 flip is
   `O(n)`, not `O(n²)`), symmetry-breaking (`A[0]=+1`), restarts, and reheating.

Reach: this solves small cases (roughly **n ≤ 12**) in seconds and self-checks VALID; beyond that,
plain annealing stalls in local minima. **That gap is the bounty.** Getting to n = 44 needs the
scale-up methods below — that's the research contribution being paid for.

## Scale-up (the real attack — where the bounty is won)

- **PSD-filtered enumeration + meet-in-the-middle.** Enumerate only PSD-admissible `(A,B)` and
  `(C,D)` *separately*; for each `(A,B)` the required complementary spectrum for `(C,D)` is
  determined, so hash `(C,D)` by spectrum and match. Turns a joint search into two smaller ones.
- **SAT + CAS** — the method that filled n = 41, 42, 43 in 2025. Encode entries as booleans and
  the autocorrelation sums as pseudo-boolean clauses; inject the PSD filter and symmetry-breaking
  as learned clauses so the solver prunes with the mathematics it can't discover itself. See the
  Kotsireas–Bright–Ganesh SAT+CAS line of work.
- **Compositional constructions** from Golay / Turyn / smaller base sequences — check the known
  composition theorems against n = 44 first; a direct construction beats any search.
- **Better metaheuristics / learned samplers** (tabu, guided flips toward the worst `T(s)`,
  RL / cross-entropy / PatternBoost-style generation of low-energy candidates).

## Submitting

A solution is `{"n":44, "A":[…45], "B":[…45], "C":[…44], "D":[…44]}` (±1 lists or '+'/'-' strings).
Verify locally with `python3 ../check_base_sequences.py your.json` before submitting.

**Re-confirm openness before final award** — this is a fast-moving area (first-unknown as of
June 2025, arXiv:2506.20296). Sources and full task context: the repo root and the bounty listing.
