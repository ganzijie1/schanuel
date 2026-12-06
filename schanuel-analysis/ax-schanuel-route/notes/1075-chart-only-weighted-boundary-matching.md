# The chart-only weighted boundary needs more than one Rees level

Status: the decreasing-`a` saturated chart alone gives the full stable
boundary rank on every audited page `s=1,...,5`; rejected source columns are
unnecessary for the lower bound.  This note derives the exact effective
shift and proves that the most natural single-leading-Ferrers-matching
strategy cannot establish the all-page theorem: it already violates Hall's
condition at `s=2`, and the raw associated-graded matrices actually lose
rank.  The missing ranks are supplied by subleading Stirling levels of
`(e^t-1)^u`.  No all-`s` boundary proof is claimed here.

## 1. Work only with the saturated chart

Put

\[
 N=(s+1)^2,\qquad R=2N,\qquad B=N+s.
\]

For every source degree `0<=u<B`, retain the `R` actual columns in the
decreasing-`a` chart of Note 1064.  This gives exactly `BR` honest source
columns.  The lower Toeplitz rank is

\[
 BR-F_s,
 \qquad F_s={s(s+1)(3s^2+8s+7)\over3},           \tag{1}
\]

by the proved Smith length and memory.  Since these columns form a subset
of the honest rectangular family, any boundary minor on them proves the
same lower bound for the full family.

Direct exact-entry reduction modulo `1000003` gives the following chart-only
chains:

\[
\begin{array}{c|l}
s&\text{lower, successive old layers, current layer}\\ \hline
1&28,34,36\\
2&128,144,160,164\\
3&376,406,436,466,472\\
4&870,918,966,1014,1062,1070\\
5&1732,1802,1872,1942,2012,2082,2092.
\end{array}                                      \tag{2}
\]

Thus every old layer gains `R-2` and the current layer gains `2s` through
the fifth page without rejected columns.  For each fixed page, modular full
rank exhibits a nonzero rational minor; (2) is a theorem for those five
pages, not merely a floating-point experiment.

## 2. Exact effective shift

Use the row-equivalent `t` coordinate, so a source monomial `T^u` becomes

\[
 T^u=(e^t-1)^u.                                  \tag{3}
\]

For a chart column `c=(a,r,v)`, put `x=tw`.  Its Rees form is

\[
 (e^t-1)^u t^{-a}f_c(x)(e^{x^2/t}-1)^v.          \tag{4}

\]

Choose a Taylor label `k=2j+epsilon`, `epsilon in {0,1}`, in the analytic
factor `f_c`.  If the exponential factor meets coefficient row
`d=2i+epsilon`, then its order is `ell=i-j`.  The entry is a nonzero scalar
multiple of

\[
 [t^{q-i-j-\epsilon+a}](e^t-1)^u.               \tag{5}
\]

At the leading level `(e^t-1)^u=t^u+...`, its first possible radial row is

\[
 q=i+j+\epsilon+u-a.                             \tag{6}
\]

Hence the effective delay, relative to the source shift `u`, is

\[
 \boxed{h=i+j+\epsilon-a}.                       \tag{7}
\]

This is where the chart weight `a` enters.  A constant Taylor change after
discarding `t^{-a}` is not degree-zero at the finite source wall; it changes
the delays (7).

## 3. The total delay is exactly the Smith defect

For `v=0,...,s`, put

\[
 n_v=2(s-v)+1,
 \qquad \sum_v n_v=N.                            \tag{8}
\]

In either parity the Hermite rows use `i=0,...,N-1`; the Taylor labels in
the `v` block use `j=0,...,n_v-1`.  Summed over both parities, (7) gives

\[
 \sum h
 =N^2+\sum_{v=0}^s n_v(n_v-1)-A_s,             \tag{9}
\]

where the sum of the chart weights is

\[
 A_s={ (s+1)(5s^2+7s+3)\over3}.                 \tag{10}
\]

Substitution yields the exact identity

\[
 \boxed{\sum h=F_s}.                             \tag{11}
\]

Thus the weighted matching has the correct *total* defect.  This explains
why it is so tempting to seek one diagonal delay decomposition of the
whole boundary.

## 4. The tempting delay distribution is impossible

If the leading matrix decomposed into `R` independent scalar delay strings,
then increasing the radial cutoff by one would add one rank for each string
whose delay has not been exhausted.  To obtain `R-2` at each of the `s` old
layers, one would want exactly two delay-zero strings (the pointed `1,w`
directions) and

\[
 h\ge s\quad\text{for every other string}.       \tag{12}
\]

This cannot be achieved even at `s=2`.  In the outer block `v=0`, the
Hermite coefficient forces `i=j`.  Therefore

\[
 h=2j+\epsilon-a=k-a.                            \tag{13}
\]

The decreasing-`a` outer chart has ten columns.  Form the bipartite graph
between those columns and Taylor indices `k=0,...,9`, retaining an edge
when `[x^k]f_c(x)` is nonzero.  Give an edge weight one when `k-a>=2`.
Exact bit-mask assignment shows

\[
 \max\#\{\text{matched edges with }h\ge2\}=6.    \tag{14}
\]

Condition (12) would require eight.  Thus no reordering of a single
standard Taylor window produces the desired two-zero delay profile.  This
is a finite Hall obstruction, not a failure to guess the correct ordering.

## 5. The associated graded really loses rank

The Hall obstruction is visible directly in the boundary matrices.  Replace
the honest multiplier `(e^t-1)^u` by its leading term `t^u`; equivalently,
use the raw-`t` source truncation.  On the same chart columns the rank chains
are

\[
\begin{array}{c|l}
s&\text{raw leading-level chain}\\ \hline
1&28,34,35\\
2&128,144,158,159\\
3&376,406,434,461,462\\
4&870,918,964,1009,1052,1054\\
5&1732,1802,1870,1937,2002,2066,2068.
\end{array}                                      \tag{15}
\]

Compare (15) with (2).  The first old layer is already full, but later old
layers and especially the current `2s` rows require lower Rees levels.  In
particular, the maximal-leading Gram coefficient proposed in Note 1072 is
zero in the missing directions; squaring it cannot restore them.

This identifies the correct next target.  One must retain the triangular
Stirling expansion

\[
 (e^t-1)^u
 =t^u\left(1+{u\over2}t+{u(3u+1)\over24}t^2+cdots\right)              \tag{16}
\]

and prove that successive levels lift every multiplicity left by (15).
The situation is analogous to a multilevel theta lift: the first symbol has
controlled multiplicity, and subleading triangular levels must cross it
without cancellation.  A proof based only on one highest Rees matching,
one Vandermonde square, or naive total positivity cannot suffice.

## 6. Precise surviving problem

Let `A^(m)` be the coefficient of `t^m` after removing the leading source
factor `t^u` in (16), and filter the quotient Gram matrix by this Stirling
level.  The required all-page statement is now:

> **Multilevel boundary lift `MBL(s)`.**  On each successive kernel left by
> `A^(0),...,A^(m-1)`, the induced map of `A^(m)` has the rank needed to
> reach the chain (2); after the `s` old layers, the restrictions of the
> current deficits `2,...,2s+1` have total rank `2s`.

Unlike the original giant matrix, `MBL(s)` has three already proved pieces:
the total defect ledger (11), the positive confluent-Vandermonde Hermite
factor, and the triangular Stirling coefficients (16).  What remains is a
uniform description of the residual kernels in (15).  No such description
is asserted here.

## 7. Verification

Run

```text
python tools/check-chart-weighted-boundary-matching.py
python tools/check-general-stable-boundary-symbol.py --chart-only 1 2 3 4
python tools/check-general-stable-boundary-symbol.py --chart-only 5
python tools/check-general-stable-boundary-symbol.py --chart-only --raw-t 1 2 3 4 5
```

The first checker proves the algebraic delay identity for a parameter range
and exhausts the `s=2` assignment graph exactly.  The other commands compare
the honest Newton coordinate with its raw leading level.  The modular ranks
are characteristic-zero nonzero-minor certificates for the displayed fixed
pages; they are not substituted for the missing all-`s` proof of `MBL(s)`.
