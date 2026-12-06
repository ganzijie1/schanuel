# The pointwise normalized Kummer bound fails at 103

## 1. The first exact counterexample

For the primitive Euler-restored target determinant

\[
 H_{n,K}=\det\left(
 \frac{(2^{K+6(i+j)}-1)G_{K+6(i+j)}(-1/2)}
 {N_{K+6(i+j)}}
 \right)_{0\le i,j<n},                                \tag{1.1}
\]

Notes 427 and 436 proposed comparing \(v_p(H_{n,K})\) with the raw
row-column Kummer exponent \(2E_p(n)\).  Exact computation now gives

\[
 n=18,\qquad K=42,\qquad p=103,\qquad t_p=17,         \tag{1.2}
\]

and

\[
 \boxed{2E_{103}(18)=2,qquad v_{103}(H_{18,42})=-21.}\tag{1.3}
\]

Thus the pointwise inequality

\[
 v_p(H_{n,K})\ge2E_p(n)                               \tag{1.4}
\]

is false.  The same defect persists:

\[
\begin{array}{c|c|c|c}
n&2E_{103}(n)&v_{103}(H_{n,K})&v_{103}(H)-2E_{103}(n)\\
\hline
18&2&-21&-23\\
19&4&-23&-27\\
20&6&-25&-31.
\end{array}                                            \tag{1.5}
\]

The script `check-normalized-kummer-counterexample.py` recomputes (1.5)
from the exact global theta polynomials.

## 2. Source of the failure

In the \(K=42\) window,

\[
 103\mid N_{126},\qquad 103^2\mid N_{228}.            \tag{2.1}
\]

These occur at moment indices \(r=14\) and \(r=31\).  The evaluated raw
primitive entries have compensating factors at weights 102 and 204, but the
raw evaluated determinant has 103-adic valuation zero for sizes 18 through
20.  After antidiagonal division by \(N_k\), its valuations become
\(-21,-23,-25\).

This exhibits both open interfaces at once.  The q-expansion Kummer factor
has not transferred to the evaluated primitive source line, and Bernoulli
normalization then creates a large non-affine antidiagonal loss.  Neither
operation is a row-column scaling.

## 3. What survives after the counterexample

The counterexample does not disprove the aggregate target

\[
 \boxed{
 \sum_{t_p<n}
 \bigl(2E_p(n)-v_p(H_{n,K})\bigr)_+\log p=O(n^2).}    \tag{3.1}
\]

Through size 20 the total valuation over contributing primes remains above
the raw predicted sum, because small primes have large positive surpluses.
Those finite surpluses do not prove (3.1): fixed-prime contributions have at
most quadratic scale and cannot absorb an uncontrolled sequence of
Bernoulli bad primes at the \(n^2\log n\) scale.

The complete reduced denominator is also large.  Its logarithm is about
108020, 127381, and 149022 at sizes 18, 19, and 20.  This cannot simply be
charged as an \(O(n^2)\) normalization.  Nor should the whole denominator be
subtracted from the Kummer gain, since most of it is balanced by numerator
and archimedean mass in the product formula.  The needed theorem is the
relative aggregate estimate (3.1) on the specified Kummer prime set.

## 4. Revised arithmetic target

The coefficient four is a raw q-expansion volume, not a pointwise valuation
theorem for the normalized evaluated determinant.  The remaining arithmetic
route must prove all of:

1. aggregate rather than pointwise Kummer--Smith retention, as in (3.1);
2. integral Hasse evaluation on the same source Pluecker line; and
3. a complete relative ledger for Bernoulli denominators and bad primes.

Note 436's archimedean upper bound is unaffected.  Note 437's exact
nonvanishing target is also unaffected.  The counterexample removes only the
strongest proposed finite-place shortcut, but it shows that source
saturation is an essential theorem rather than a bookkeeping detail.
