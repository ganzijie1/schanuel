# A moving weight window transfers depletion back to the raw block

> **Update (Note 436).**  The shifted one-sided spectral upper bound is now
> unconditional by absolute Cauchy--Binet.  Only a reverse asymptotic or the
> independent assertion that the exact determinant is nonzero requires
> signed noncancellation.

## 1. Finite-depth transfer lemma

Let \(R\) be a DVR with uniformizer \(p\), let \(t\ge1\), and let
\(h\in R\).  Write

\[
 \Delta=T^t-h.
\]

Suppose two sequences in \(R\) are related by

\[
 u_j=d_j+p^{K+cj-1}v_j,\qquad c\ge0,                     \tag{1.1}
\]

with \(v_j\in R\).  Then for every \(r\ge0\),

\[
 \Delta^r(u-d)_j\in p^{K-1}R.                           \tag{1.2}
\]

Indeed, expanding \((T^t-h)^r\) expresses the left side as an integral
linear combination of terms

\[
 p^{K+c(j+\ell t)-1}v_{j+\ell t},
 \qquad 0\le\ell\le r,
\]

and every exponent is at least \(K-1\).

### THEOREM 1.1

Assume, for \(0\le r\le2n-2\),

\[
 \Delta^r d_j\in p^rR.                                  \tag{1.3}
\]

If \(K-1\ge2n-2\), then the same congruences hold for \(u_j\), and

\[
 v_p\det(u_{i+j})_{0\le i,j<n}
 \ge2\sum_{a=0}^{t-1}\binom{L_a}{2},                    \tag{1.4}
\]

where \(L_a=\#\{0\le i<n:i\equiv a\pmod t\}\).

The first assertion follows from (1.2).  The second is exactly the row-and-
column Newton argument of Note 405; the largest mixed difference used is
\(\Delta^{r+s}\) with \(r+s\le2n-2\).

## 2. Application to Eisenstein p-depletion

For weights

\[
 k_j=K+6j
\]

the raw and depleted Eisenstein values satisfy formally

\[
 E_{k_j}=E_{k_j}^{(p)}+p^{k_j-1}V_pE_{k_j}.             \tag{2.1}
\]

Consequently Theorem 1.1 applies whenever all three terms are represented in
one integral theta evaluation lattice and the Hasse multiplier \(h_p\) is
p-integral.  Choosing

\[
 6\mid K,\qquad K\ge2n-1                                \tag{2.2}
\]

then transfers the entire first-level depleted Kummer filtration back to the
*raw level-one Hankel determinant*, provided the stated common-integral-lattice
hypothesis has first been proved.  Under that hypothesis no \(p\)-isogenous
coordinate remains in the global auxiliary.

This condition is not automatic for the primitive checkerboard entries
\(G_k(-1/2)/N_k\).  At an irregular prime, division by \(N_k\) can make
\(V_pE_k/N_k\) nonintegral.  Thus the lemma removes the oldform gluing problem
only after the primitive source-lattice comparison; it does not prove that
comparison.

This is a finite-depth statement.  It does not claim that the raw family is a
p-adic family to all orders.  It uses only the orders actually consumed by an
\(n\times n\) determinant.

## 3. Why a fixed low weight missed the transfer

With the original window \(K=6\), equation (1.2) controls only differences of
order at most five.  The deepest row-column entry has order \(2n-2\), so the
argument fails as \(n\) grows.  The obstruction in Note 423 is therefore real
for a fixed window but is not stable under a moving starting weight.

For higher \(p^a\)-Kummer layers, replace (2.2) by

\[
 K-1\ge D_n,
\]

where \(D_n\) is the largest p-adic order demanded by the chosen nested
p-ordering.  The first Kummer layer is the relevant initial target because its
formal finite-place coefficient \(4\) already exceeds the checkerboard
coefficient \(3\).

## 4. The spectral block becomes smaller after the shift

The exact identity of Note 403 writes a normalized target value of weight
\(k\) as a signed spectral power sum

\[
 a_k=\sum_\nu c_\nu\alpha_\nu^k
\]

after removing a common geometric theta-period factor.  Starting the Hankel
window at \(K\) replaces the spectral weights \(c_\nu\) by
\(c_\nu\alpha_\nu^K\), while leaving the nodes \(\alpha_\nu^6\) unchanged.
Thus every Cauchy--Binet term acquires

\[
 \prod_{\nu\in I}\alpha_\nu^{K-6}.                      \tag{4.1}
\]

The ordered checkerboard spectrum has
\(|\alpha_\nu|=\nu^{-1/2+o(1)}\).  Subject to the same signed
noncancellation required in Note 403, a shift

\[
 K=\kappa n+O(1)
\]

therefore changes the logarithmic determinant scale by

\[
 -\frac{\kappa}{2}n^2\log n+O(n^2),                    \tag{4.2}
\]

in addition to the original \(-3n^2\log n+O(n^2)\).  The moving window does
not pay back the Kummer gain at the archimedean spectral place; it strengthens
the contraction.

Equation (4.2) remains conditional on uniform control of cancellation between
signed spectral minors.  The positive unnormalized moment formula still gives
nonvanishing, but not the required lower bound for the normalized signed sum.

## 5. Exact finite audit

For each \(2\le n\le10\), choose the least multiple of six satisfying
\(K\ge2n+1\), form

\[
 H_{n,K}=
 \det\left(
 \frac{G_{K+6(i+j)}(-1/2)}{N_{K+6(i+j)}}
 \right)_{0\le i,j<n},
\]

and evaluate it exactly.  The logarithms are:

| \(n\) | \(K\) | \(\log|H_{n,K}|\) |
|---:|---:|---:|
| 2 | 6  | -3.621676 |
| 3 | 12 | -12.159842 |
| 4 | 12 | -28.662034 |
| 5 | 12 | -59.701852 |
| 6 | 18 | -119.266731 |
| 7 | 18 | -177.197345 |
| 8 | 18 | -249.999244 |
| 9 | 24 | -376.184928 |
| 10 | 24 | -485.704848 |

The last two unshifted values from Note 402 are \(-255.309\) and \(-342.226\).
This finite calculation is consistent with (4.2), but is not used as its
proof.

## 6. Remaining arithmetic target

The route is now sharper than the adelic-gluing target of Notes 404--405:

### TARGET 6.1 (integral depleted window)

Construct one global integral theta normalization of the shifted raw columns
such that, at every contributing prime \(p\),

1. the p-depleted values and \(V_p\)-values lie in the same local integral
   evaluation lattice;
2. the constant terms satisfy the iterated Kummer congruences through depth
   \(2n-2\);
3. the Hasse multipliers are integral; and
4. after source Pluecker saturation, the first-layer row-column volume retains
   coefficient \(4n^2\log n+O(n^2)\).

Theorem 1.1 then transfers that volume to one rational raw determinant.  The
two remaining global tasks are Target 6.1 and the shifted uniform signed
spectral noncancellation estimate.  Unlike prime-dependent p-depletion
gluing, both now concern the same level-one determinant line.
