# Note 2106. One paired minor almost saturates the full signed determinant

## 1. Exact adjacent-channel factorization

The two-channel matrix has beta exponents \(b\) and \(b+1\):

\[
 C_{rk}=\sum_{m=0}^{L-1}\Lambda(P_rx^m)B(m+b+k+1,q+1)
 +\sum_{m=0}^{L-1}\eta_m\Lambda(D_rx^m)
 B(m+b+k+2,q+1).                                    \tag{1.1}
\]

Introduce \(L+1\) beta features

\[
 H_{a,k}=B(a+b+k+1,q+1),\qquad0\leq a\leq L,       \tag{1.2}
\]

and row columns

\[
 U_{r,0}=\Lambda(P_r),                               \tag{1.3}
\]

\[
 U_{r,a}=\Lambda(P_rx^a)+\eta_{a-1}\Lambda(D_rx^{a-1}),
 \qquad1\leq a\leq L-1,                             \tag{1.4}
\]

\[
 U_{r,L}=\eta_{L-1}\Lambda(D_rx^{L-1}).             \tag{1.5}
\]

Then

\[
 \boxed{C=UH}.                                       \tag{1.6}
\]

This retains both unpaired endpoints from Note 2075.  Cauchy--Binet is now
an exact sum over \(n\)-subsets \(A\subset\{0,\ldots,L\}\):

\[
 \det C=\sum_{|A|=n}\det U_{:,A}\det H_{A,:}.       \tag{1.7}
\]

The beta determinant is exactly the alternant of Note 1896, with the
features \(a\in A\).  Thus (1.7) is the finite paired-minor object whose
continuum rate was isolated as CPMVE in Note 2105.

## 2. Direct paired optimization

At the first literal Catalan scale

\[
 (n,L,b,q)=(48,59,7,4),                               \tag{2.1}
\]

use the beta-derived common phase

\[
 (M_1,M_2)=(24,53),\qquad\eta=(+,-,+).               \tag{2.2}
\]

Starting from the feature set which maximizes \(|\det H_{A,:}|\), optimize
the paired quantity

\[
 \log|\det U_{:,A}|+\log|\det H_{A,:}|              \tag{2.3}
\]

by exact one-column exchanges.  If column position \(j\) is replaced by
\(u\), the determinant multiplier is

\[
 (U_{:,A}^{-1}u)_j.                                  \tag{2.4}
\]

Arb balls certify every accepted multiplier and every recomputed
determinant.  After 16 improving exchanges the omitted features are

\[
 \boxed{8,10,12,13,14,15,16,18,25,26,28,30}.        \tag{2.5}
\]

The beta-only optimum has rates

\[
 {1\over n^2}\log|\det H|=-1.5685897319\ldots,
\qquad
 {1\over n^2}\log|\det U|=5.3476293171\ldots,       \tag{2.6}
\]

so its paired rate is only

\[
 3.7790395852\ldots.                                  \tag{2.7}
\]

The coupled exchange optimum instead has

\[
 {1\over n^2}\log|\det H|=-1.6820157496\ldots,      \tag{2.8}
\]

\[
 {1\over n^2}\log|\det U|=5.8214148918\ldots,       \tag{2.9}
\]

and hence

\[
 \boxed{\mathcal I_{\rm pair}=4.139399142164318\ldots.} \tag{2.10}
\]

The row minor willingly pays a worse beta energy in exchange for a much
larger signed Catalan minor.  This is the concrete coupling missing from a
beta-only Euler--Lagrange calculation.

## 3. Comparison with the complete determinant

The exact full matrix at the same phase has

\[
 {1\over n^2}\log|\det C|=4.141315175391958\ldots.   \tag{3.1}
\]

Therefore the locally optimized single summand differs by only

\[
 \boxed{0.0019160332276407\ldots}                    \tag{3.2}
\]

per \(n^2\), or \(4.41454\ldots\) in the unnormalized logarithm.  For
comparison,

\[
 {1\over n^2}\log {60\choose48}=0.01213847\ldots,   \tag{3.3}
\]

so the gap is fully compatible with the finite sum in (1.7).  No claim is
made that the exchange optimum is global, but it already nearly saturates
the full determinant and is far closer than the beta-only saddle.

## 4. Consequence for the nonlinear phase problem

The correct continuum object is not a signed Andreief pointwise potential
and not the beta obstacle problem alone.  It is the large-deviation limit
of the paired summands (1.7).  The empirical optimizer (2.5) also shows
that the occupancy need not have the beta-only saturated--free--saturated
shape: the row minor opens several gaps below the first phase interface
and then fills the entire high terminal block.

The next analytic target is now precise:

> **Paired-minor rate theorem (PMRT).**  Prove a continuum functional for
> \(n^{-2}\log|\det U_{:,A}^{\sigma}|\), uniformly for feature measures
> with density at most one, and combine it with Note 2105's exact beta
> functional.  Its KKT equations, together with equality of the two signed
> row actions, define the nonlinear phase boundary.

Only after PMRT is available is an Euler--Lagrange-derived phase scan
mathematically meaningful.

## 5. Reproducibility

Run

```text
python tools/explore-note2106-paired-minor-rate.py --scale 1 --bits 1024 --phase 0.4:0.9 --optimize-paired
python tools/check-note2106-paired-minor-factorization.py
```

