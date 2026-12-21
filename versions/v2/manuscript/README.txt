Zelinsky's conjecture on the prime divisors of factorial powers plus one
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex twice.
The bibliography is in note.tex. Use a TeX distribution with Latin Modern.

Theorem 1 and its applications have written proofs. The final limit of
Corollary 2, H((n!)^n+1) tending to one, is proved by the Lean declaration
ZelinskyFactorialPower.result at
https://github.com/the-omega-institute/trureturing/blob/74acadd20e08e9582da3ab1767a129b2145a8695/D5/S3/Arith/Abundancy/ZelinskyFactorialPower.lean#L450

Run python3 verify.py (Python 3.8 or later). The sieve covers all primes
p <= n^3 for 2 <= n <= 48 for (n!)^n+1. Trial division covers all factors
for 2 <= n <= 5. The counts split the sieve at p^4 <= n^7 and then at
order^4 <= n. These illustrative cutoffs are independent of Theorem 1.
The expected output is in finite-check.txt.
