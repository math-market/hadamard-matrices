# Submissions

Add your matrix as `submissions/<your-handle>.json`, via a **pull request from your fork**:

```json
{"n": 668, "H": ["+-+-...", "++--...", ...]}
```
- `n` — the order (must be `1`, `2`, or a multiple of `4`).
- `H` — `n` rows, each a list of `±1` **or** a string of `n` `'+'/'-'` characters.
- Optional `"skew": true` to also require a skew-Hadamard matrix (`H + Hᵀ = 2I`).

On your PR, GitHub Actions runs [`../check.py`](../check.py) and reports **VALID** or **INVALID**,
flagging any submission at a currently-open order (668, 716, 892) as a record.

Run it locally first: `python3 check.py submissions/<your-handle>.json`.

Partial results — a Williamson quadruple, a supplementary difference family, or base/Golay
sequences that feed a construction — go under `submissions/<your-handle>/` with a short note on
which order they target; each is separately checkable and creditable.
