# One Hasse-character layer has only one-over-24 quadratic content energy

The positive-density cancellation of Note 2323 must be compared with the
actual determinant energy, not only counted qualitatively.

At a prime `p=2m+1`, the sign multiplicity from Note 2324 is
\[
 b_m={m\over6}+O(1)={p\over12}+O(1).                 \tag{1}
\]
Suppose optimistically that every such sign direction supplies one primitive
factor `p`.  Summing over the two residue classes gives
\[
 C(N)=\sum_{\substack{p\le2N\\p=7,11\ (24)}}b_{(p-1)/2}\log p. \tag{2}
\]
The prime number theorem in arithmetic progressions yields
\[
 \boxed{C(N)\sim {N^2\over24}.}                      \tag{3}
\]
Indeed, the two classes have total density `1/4`, and
`sum_{p<=x}p log p ~ x^2/2`.

Exact enumeration through `N=100000` gives
\[
 {C(N)\over N^2}=0.0418545\ldots,                    \tag{4}
\]
already close to `1/24=0.0416667...`.

This is far too small to repair the old hybrid determinant of Note 2264,
whose primitive denominator deficit was about `13 N^2`.  Therefore:

1. the extended-flattening complex must first remove the hybrid-splice
   denominator loss rather than merely add content to it;
2. a single Hasse layer cannot suffice;
3. the required surplus must use repeated `p`-blocks or `p^s` levels, exactly
   the multilevel theta lift anticipated earlier.

Equation (3) is a useful quantitative gate.  Any proposed rectangular
packet whose real/finite-place deficit exceeds `1/24` after normalization
is ruled out before expensive determinant computation unless it proves an
additional multilevel valuation.

Scanner: `tools/scan-note2332-single-hasse-layer-energy.py`.

