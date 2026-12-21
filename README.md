# Zelinsky's conjecture on the prime divisors of factorial powers plus one

**Authors:** Haobo Ma, Wenlin Zhang

We prove Zelinsky's Conjecture 36 (Integers 23 (2023), A13, p. 17) by grouping prime divisors of (n!)^n+1 by multiplicative order and showing that the product of p/(p−1) over these distinct primes tends to one. For (n!)^m±1 the same limit holds uniformly for 1 ≤ m ≤ n^A with any fixed A > 0, with error O_A((log log n)^2/log n). Our general bound depends only on the distinct prime divisors of the exponent.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25464242](https://doi.org/10.5281/zenodo.25464242)
- Concept DOI: [https://doi.org/10.5281/zenodo.25464241](https://doi.org/10.5281/zenodo.25464241)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [zelinsky-2023-conjecture-36](https://mathesis-omega-research.apps.chrono-ai.fun/papers/zelinsky-2023-conjecture-36?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Zelinsky's conjecture on the prime divisors of factorial powers plus one. Mathesis, version 2. https://doi.org/10.5281/zenodo.25464242

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/74acadd20e08e9582da3ab1767a129b2145a8695/D5/S3/Arith/Abundancy/ZelinskyFactorialPower.lean#L450) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/74acadd20e08e9582da3ab1767a129b2145a8695/D5/S3/Arith/Abundancy/ZelinskyFactorialPower.lean#L450) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/74acadd20e08e9582da3ab1767a129b2145a8695/D5/S3/Arith/Abundancy/ZelinskyFactorialPower.lean#L450) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
