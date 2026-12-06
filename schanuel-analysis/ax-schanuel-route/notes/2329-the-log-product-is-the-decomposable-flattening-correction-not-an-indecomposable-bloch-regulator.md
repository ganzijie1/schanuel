# The log product is the decomposable flattening correction, not an indecomposable Bloch regulator

The Smith computation of Note 2328 has a conceptual explanation in the
extended Bloch group.

## 1. Rogers corrections

Write `a=log2`, `b=log3`.  For the real flattenings of the four non-cusp
arguments, the logarithm pairs are
\[
\begin{array}{c|cc}
z&\log z&\log(1-z)\\\hline
1/3&-b&a-b\\
2/3&a-b&-b\\
-1/2&-a&b-a\\
1/2&-a&-a.
\end{array}                                          \tag{1}
\]
At `-1/2`, this means subtracting one `pi i` from the principal logarithm;
it is precisely a flattening choice.

The Rogers correction to `Li_2(z)` is
`(1/2) log(z) log(1-z)`.  Pairing (1) with the target weights gives
\[
 \begin{aligned}
 &{1\over2}(-b)(a-b)
 -{1\over2}(a-b)(-b)\\
 &\quad+(-a)(b-a)-(-a)(-a)
 =-ab.                                                \tag{2}
 \end{aligned}
\]
Therefore the five-sheet identity of Note 2257 becomes
\[
 \sum_z w_z\left[
 \operatorname {Li}_2(z)+{1\over2}\log z\log(1-z)
 \right]=0                                           \tag{3}
\]
for the real flattening, including the degenerate cusp convention.

With the principal logarithm at `-1/2`, the right side is instead
`pi i (b-a)`; the difference is exactly the branch lattice.

## 2. Location of the target period

Equation (3) shows that `log2 log3` is not an indecomposable Bloch regulator
of the five-sheet cycle.  It is the negative of its decomposable flattening
correction:
\[
 \boxed{\log2\log3
 =-\sum_z{w_z\over2}\log z\log(1-z).}                 \tag{4}
\]
In motivic terms, the target lies in the `K_1 tensor K_1` logarithmic
period, while the ordinary Bloch class lies in the indecomposable `K_3`
piece and is only small torsion after reduction.

This explains why saturation of the modular/Bloch orbit loses the target:
it deliberately quotients out the flattening lattice where (4) lives.  It
also reconnects the arithmetic branch to the geometric obstruction in
Notes 2271--2272: one-motive and ordinary Bloch period theorems stop before
the required tensor faithfulness.

## 3. Consequence for the determinant architecture

The rectangular complex must retain the two logarithm columns all the way
through its Smith/Fitting audit.  The desired `p`-content cannot live in the
ordinary Bloch homology; it must be a nontrivial extension/Bockstein coupling
between
\[
 \text{pre-Bloch orbit relations}
 \quad\text{and}\quad
 \langle\log2,\log3\rangle^{\otimes2}.               \tag{5}
\]
Equivalently, the cusp border is not an extra scalar column.  It records the
extension class that converts the torsion Bloch cycle into the decomposable
period (4).  Any construction that removes the log columns before primitive
normalization necessarily returns to the failed hybrid splice.

Checker: `tools/check-note2329-flattening-correction-is-log-product.py`.

