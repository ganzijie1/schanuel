# Note 1769. Endpoint-normalized pivots show a candidate superquadratic obstruction

## 1. A superquadratic candidate obstruction to the proposed pivot bound

Note 1765 identified the reduced leakage matrix `M_m`, with
`n=m-3`, and proved

\[
 \det M_m=\kappa_m b^{B_n+n}(b-1)^{B_n},
 \qquad B_n={n(n+1)(n+2)\over3}.                       \tag{1.1}
\]

The proposed next step was to remove the exact powers of `b` and `b-1`
from every matrix and augmented Bareiss pivot and prove quadratic height
for every normalized pivot.  Exact data strongly indicate that this cannot
hold.  Already the final matrix
pivot, after precisely that normalization, is `kappa_m`, and

\[
 \boxed{
  \prod_{r=1}^{n}(r!)^r\mid\kappa_m}                   \tag{1.2}
\]

This divisibility is verified exactly for `n<=7`.  Its all-`n` form is a
remaining proof obligation; Section 3 records the proposed
falling-factorial mechanism, not yet a complete determinant/Smith proof.

Conditional on the all-`n` form of (1.2),

\[
 \log|\kappa_m|=\Omega(n^3\log(n+1)),                 \tag{1.3}
\]

which is strictly larger than `O(m^2 log m)`.

Thus the checked range rejects a naive small-pivot heuristic.  An all-`n`
proof of (1.2) would show that endpoint normalization alone cannot prove
the desired height of the
solution `z_+`.  The large factor is a consecutive-node lattice volume;
it occurs in both the matrix and augmented pivots and must be cancelled
before their ratio is estimated.

This note identifies the candidate obstruction and the required replacement
by a ratio/primitive-pivot lemma; it does not yet prove the all-`n`
superquadratic lower bound.

## 2. Exact endpoint valuations of the final pivot

For the final Bareiss pivot the valuations are

\[
 \boxed{
 \nu_b=B_n+n,\qquad \nu_{b-1}=B_n.}                   \tag{2.1}
\]

The fraction-free forward-difference elimination in Note 1765 extracts at
level `r`

\[
 b^{r(r+1)+1}(b-1)^{r(r+1)}.                           \tag{2.2}
\]

Summing (2.2) for `1<=r<=n` gives (2.1).  These are exact because their
sum equals the total `b` degree and the final consecutive-node pivot is
nonzero.

The situation for proper leading Bareiss pivots is subtler.  Exact tests
show that, for fixed ambient `m`, a proper leading principal minor is not
in general a monomial in `b` and `b-1` after removal of the factors
predicted by its size.  Boundary polynomials remain.  Hence there is no
ambient-independent valuation table depending only on the pivot number.
This also rules out the simplest Pascal recurrence proposed after Note
1765.

## 3. The consecutive-node volume divisor is still conjectural

Use the falling-factorial basis

\[
 1,z^{\underline1},\ldots,z^{\underline n}
\]

for the node evaluations in the pencil of Note 1765.  At elimination
level `r`, conversion from values at `1,...,r` to the `r`-th forward
difference suggests a factor `r!`, and the exterior expansion has `r`
active slots.  This suggests, but does **not** prove, that the level-`r`
numerator before division contains

\[
 (r!)^r.                                                \tag{3.1}
\]

The previous wording implicitly promoted this slot count to a determinant
divisibility statement.  That promotion is invalid: a Bareiss update
divides by the preceding pivot, and the same factorial can occur in that
divisor.  Exact division proves integrality of the quotient, not survival
of a proposed factor.  Thus neither (3.1) nor (1.2) is currently an
all-`n` theorem.  A valid proof must give an explicit coefficient--
evaluation factorization, its Smith factors, or a complete prime-by-prime
numerator/previous-pivot ledger.  Note 1772 gives the first factorization
and isolates the remaining coefficient determinant.  The finite checker
confirms (1.2) through `n=7`, but does not establish it for arbitrary `n`.

For `r` in `[ceil(n/2),n]`, Stirling's elementary lower bound gives

\[
 \log(r!)\ge c r\log r.
\]

Thus

\[
 \log|\kappa_m|
 \ge\sum_{r=1}^nr\log(r!)
 \ge c' n^3\log(n+1),                                  \tag{3.2}
\]

which would prove (1.3).  The observed obstruction exists even at a fixed anchor such
as `b=2`; it is unrelated to parameter height.

## 4. Exact height data

The bit heights of the endpoint-normalized final pivots for `m=4,...,10`
are

\[
\begin{array}{c|rrrrrrr}
m&4&5&6&7&8&9&10\\ \hline
\lceil\log_2(|\kappa_m|+1)\rceil
 &10&37&92&186&328&533&812.
\end{array}                                             \tag{4.1}
\]

The ratios to `m^2` are

\[
 0.62,1.48,2.56,3.80,5.12,6.58,8.12,
\]

and increase rapidly.  This is consistent with the candidate
superquadratic lower bound (3.2).  The data do not imply the all-`n`
lower bound.

The exact constants also satisfy (1.2) through `m=10`; after division the
quotients remain integers.

## 5. Correct replacement: primitive augmented ratios

Let `Delta_k` be a matrix Bareiss pivot and `Gamma_(k,j)` the augmented
pivot which ultimately produces the `j`-th solution coordinate.  Write

\[
 \Delta_k=b^{e_k}(b-1)^{f_k}V_k\widehat\Delta_k,
 \qquad
 \Gamma_{k,j}=b^{e'_{k,j}}(b-1)^{f'_{k,j}}
 V_k\widehat\Gamma_{k,j},                              \tag{5.1}
\]

where `V_k` is the full consecutive-node content, including the factorial
volume factors such as (3.1).  The same `V_k` occurs because the augmented
right side is the first Taylor leakage of the same cardinal pencil.

The solution depends on ratios of the form

\[
 {\Gamma_{k,j}\over\Delta_k},                          \tag{5.2}
\]

so `V_k` cancels.  The viable remaining statement is:

> **Primitive augmented-ratio lemma.**  After cancelling the complete
> gcd/content `V_k` shared by the matrix and augmented pivots, the
> numerator and denominator of every ratio (5.2) have logarithmic `l1`
> height `O(m^2(log(m+1)+h(b)))`.

This lemma is compatible with a quadratic solution even though the raw
and endpoint-normalized pivots are superquadratic.  It must be proved by
a simultaneous primitive-part recurrence, not by separately bounding
the two pivots.

## 6. Consequence for the clean inverse project

The negative result here does not disprove quadratic height for `z_+` or
for the clean inverse.  It disproves one proposed proof invariant: raw
Bareiss pivot height after only `b, b-1` normalization.

The remaining local task is now more precise:

1. identify the complete shared consecutive-node content `V_k` at each
   augmented elimination stage;
2. cancel it before measuring coefficient height;
3. prove a quadratic bound for the resulting primitive ratios.

Any argument that bounds `Delta_k` and `Gamma_(k,j)` separately before
this cancellation necessarily sees the lower bound (3.2).

## 7. Exact checker

`tools/check-endpoint-normalized-pivot-obstruction.py` recomputes the
normalized constants through `m=10`, records (4.1), and verifies the exact
divisibility (1.2).  It also tests at `b=2,3,4` that only the full pivot has
the clean endpoint monomial normalization; proper prefixes retain
ambient-dependent boundary factors.
