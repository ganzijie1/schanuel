# The square power-resonance Cauchy determinant has a one-sixth cubic deficit

The variable-prime family of Notes 2346--2347 naturally suggests the
interpolation kernel
\[
 C_{mn}={1\over 2^m3^n-1},\qquad1\le m,n\le M.       \tag{1}
\]
Its poles are precisely the multiplicative resonance divisors.  The exact
Cauchy double-alternant formula is
\[
 |\det C|=
 {\displaystyle
  \prod_{i<j}(2^j-2^i)\prod_{i<j}(3^j-3^i)
  \over\displaystyle
  \prod_{i,j}(2^i3^j-1)}.                           \tag{2}
\]

## 1. Exact energy ledger

The resonance denominator has logarithm
\[
 \sum_{i,j}\log(2^i3^j-1)
 ={1\over2}\log6,M^3+O(M^2).                      \tag{3}
\]
The two Vandermonde factors return
\[
 \sum_{i<j}\log(2^j-2^i)
 +\sum_{i<j}\log(3^j-3^i)
 ={1\over3}\log6,M^3+O(M^2).                      \tag{4}
\]
Consequently
\[
 \boxed{-\log|\det C|
 ={1\over6}\log6,M^3+O(M^2).}                     \tag{5}
\]
The checker verifies (2) exactly through `M=6` and numerically observes the
normalized deficit tending to `log(6)/6`.

## 2. Meaning for interpolation determinants

The full rectangular resonance grid does amortize the individual parameter
search, but the ordinary square Cauchy determinant remains on the wrong side
of the energy inequality.  Its resonance primes are exactly repaid in part
by the two axis Vandermondes, leaving the positive cubic denominator cost
(5).

This rules out the lowest-complexity version of “variable prime resonance
+ interpolation determinant.”  It also supplies a sharp target for the
actual Ferrers/Hermite construction: confluence, boundary quotienting, or
the extra flattening columns must improve the cubic coefficient by more than
\[
 {\log6\over6}=0.298626\ldots .                     \tag{6}
\]

The comparison with Note 2342 suggests where such an improvement could
enter.  The two edge columns are not independent Cauchy columns: their mixed
boundary is identified with the cusp Tate square.  A chain-level quotient
can therefore remove a family of denominator columns before taking the
Fitting determinant.  Formula (5) is the baseline against which that
quotient must be measured.

The next computation is to replace the square by the smallest nontrivial
Ferrers/confluent shape retaining both edge columns, derive its double-
alternant formula, and see whether the missing `1/6` is reduced or merely
redistributed.

Checker: `tools/check-note2348-resonance-cauchy-determinant.py`.
