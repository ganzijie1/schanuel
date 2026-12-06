# The marked Cartan first layer removes the known Katz `1/6` comparison cost

## Status

- **THEOREM (nonarchimedean local ledger):** the low Airy layer is identified
  with its own Dwork additive-character/Cartan lattice by fixed integral
  gauges; there is no additional Frobenius-linear *finite-place lattice*
  loss.
- **METRIC TARGET / CONDITIONAL POSITIVE:** if the marked quotient metric has
  global comparison cost `o(T)`, the high Airy quotient again has the strict
  margin `2/3-1/2=1/6` per Frobenius level.
- **OPEN:** prove that the global Padé/Hermite chain map preserves the marked
  Cartan quotient metric.  Without that strict descent, the local margin
  cannot enter a product formula.

## 1. The old critical cancellation

For cubic Airy, the two finite slopes are

\[
 \lambda_1=\frac13,
 \qquad \lambda_2=\frac23,                                \tag{1.1}
\]

while the pure complex weight of each companion direction is

\[
 w=\frac12.                                               \tag{1.2}
\]

The high quotient appears to have margin

\[
 \lambda_2-w=\frac16.                                    \tag{1.3}
\]

Note 847 showed that the standard Katz raw/divided first layer compares
weight `1/3` finite data with a weight-`1/2` complex lattice.  Its metric
cost is

\[
 w-\lambda_1=\frac16,                                    \tag{1.4}
\]

which cancels (1.3).

## 2. Cartan/Dwork first layer is an internal identification

The replacement first layer is not an external theta lattice:

1. Note 874 identifies the `A_(p-1)` Cartan lattice with the augmentation
   lattice of the same additive character used by Dwork Frobenius.
2. Note 876 identifies the fixed `p=7` three-level quotient and its marked
   endpoint with the `A_6` discriminant line.
3. Note 877 extends that comparison over the good parameter disk and every
   Hasse--Hermite order by bounded integral gauges.
4. Note 875 gives a canonical marked quotient metric with no depth-growing
   left-selector norm.

Hence the low layer is transported inside one coefficient/vanishing-cycle
object.  At the selected finite place its lattice-comparison distortion is

\[
 O(1),                                                     \tag{2.1}
\]

not `(w-lambda_1)T`.

This does not yet determine the global Arakelov degree of the filtered first
line.  The natural complex Cartan metric can still carry a linear degree
which is invisible to the finite-place integral gauge.  Note 875 proves only
that the marked *residual quotient selector* is uniformly bounded.  The
global strictness assertion is exactly the metric target below, not a
consequence of local Smith equivalence alone.

## 3. Reopened high-layer margin

Assume the globally metrized first-layer comparison costs `o(T)`.  Then,
after removing that internally realized first layer, the second quotient has
finite valuation

\[
 \frac{2T}{3}\log7+O(1)                                  \tag{3.1}
\]

and complex weight cost

\[
 \frac{T}{2}\log7+O(1).                                  \tag{3.2}
\]

Thus the conditional net quotient margin is

\[
 \boxed{\frac{T}{6}\log7+O(1).}                          \tag{3.3}
\]

For `T=3q`, this is `(q/2)log 7+O(1)`.  The first-layer Cartan plumbing
simultaneously gives the cyclic residual receiver `O/(7^q mu)`; it does not
replace `mu` by `mu^q`.

## 4. Conditional global inequality

The fixed-defect Padé/Pluecker packet has total algebraic height and grid
cost

\[
 C_mL\log L+O_m(L).                                       \tag{4.1}
\]

If the global same-period chain map has only this cost plus `o(T)` metric
distortion, then choosing

\[
 T>\frac{6(C_m+\epsilon)}{\log7}L\log L                  \tag{4.2}
\]

makes (3.3) dominate (4.1).  The resulting strict product-formula/Fitting
inequality would contradict the length-one minimal circuit bound.

Equation (4.2) is a conditional numerical endgame, not a proof that the
global map exists.

## 5. Sole remaining comparison gate for this route

Construct an algebraic/adelic filtered chain map whose:

1. finite localization is the marked Cartan comparison of Note 877;
2. complex framing error is the algebraic Padé Pluecker packet of Notes
   842 and 845;
3. first quotient is the cyclic Cartan plumbing, with its marked metric;
4. second quotient is the high Airy line with complex weight `1/2`; and
5. kernel, cokernel, and grid descent cost are `O(L log L)+o(T)`.

This is stronger and more explicit than the old `FIL-COMP` target: every
local module, marking, slope, and metric is now fixed.  Only strict global
same-period descent remains unproved.
