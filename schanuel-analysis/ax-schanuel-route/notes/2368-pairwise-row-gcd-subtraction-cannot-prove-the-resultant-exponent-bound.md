# Pairwise row-GCD subtraction cannot prove the resultant-exponent bound

For the row resultants of Note 2367,
\[
 P_{m,M}=\prod_{n=1}^M(2^m3^n-1),
\]
the elementary inequality
\[
 \log\operatorname {lcm}_{m\in S}P_{m,M}
 \geq\sum_{m\in S}\log P_{m,M}
 -\sum_{m<r\in S}\log\gcd(P_{m,M},P_{r,M})       \tag{1}
\]
is valid, but asymptotically unsuitable.

For all rows, the normalized right side of (1) is `.3328` at `M=8`,
`.1610` at `M=10`, and already negative at `M=12`.  The failure is caused
by primes meeting three or more rows: pairwise subtraction removes the same
prime repeatedly although an LCM removes only the repeated valuations.

Sparse selection does not repair the asymptotic problem.  Searching both
top intervals and a greedy marginal-gain selection gives the best observed
normalized pairwise lower bounds
\[
\begin{array}{c|rrrrrr}
M&12&16&20&24&30&40\\ \hline
M^{-3}B_2(S)&.3851&.3386&.3078&.2642&.2546&.2247,
\end{array}
\]
where `B_2(S)` denotes the right side of (1).  It falls below the required
`log(6)/6=.298626...` by `M=24`.

Hence a successful proof of Note 2367(8) must retain higher collision
multiplicity.  Equivalent viable languages are:

1. the prime-by-prime maximum `max_m v_p(P_{m,M})`;
2. the content of the companion adjugate `q_M`;
3. the full local Artin/Smith filtration of the resonance lattice.

Replacing that filtration by a sum of pairwise GCD bounds loses the precise
multilevel theta information that the construction was designed to keep.

Checker: `tools/check-note2368-pairwise-row-gcd-no-go.py`.
