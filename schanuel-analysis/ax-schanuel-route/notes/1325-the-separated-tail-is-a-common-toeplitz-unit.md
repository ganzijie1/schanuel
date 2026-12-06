# The separated tail is a common Toeplitz unit

> **LOCAL SCOPE (Note 1328).**  The Toeplitz theorem concerns one genuine
> critical quotient block.  Its norm control is an ingredient for the
> global page filtration, not a one-page quadratic-order auxiliary
> polynomial.

## 1. Exact phenomenon

At the separated critical width \(L=2s+1\), remove the single \(j=2\)
body column and normalize every tail column by its diagonal entry.  Exact
characteristic-zero reduction gives the same unit upper-triangular
Toeplitz matrix in the two reflection signs.

For \(s=2\) it is

\[
\begin{pmatrix}
1&-341/70&-16687/1680\\
0&1&-341/70\\
0&0&1
\end{pmatrix}.                                    \tag{1.1}
\]

For \(s=3\) its first row is

\[
\left(
1,\,
-{32891\over6930},\,
-{13915003\over1201200},\,
{125391268693\over1475674200},\,
-{12197201321117509\over212709581884800}
\right).                                          \tag{1.2}
\]

The inverse is Toeplitz as well.  This is much stronger than tail
nonvanishing: all tail elimination is division by one truncated unit
series, rather than a product of unrelated corrected-lift inverses.

At \(s=4,L=9\), the full rational RREF is already expensive, but the
finite-field quotient has the same seven-by-seven Toeplitz tail.  The
minus block is the negative of the plus block before column
normalization, so their normalized units again agree exactly.

## 2. Why Toeplitz is the expected exact structure

For \(c_j=(0,j,1,s)\), the reflected part of the bivariate endpoint symbol
in Note 1291 is

\[
 y^{L-j}(1+ty)^j(e^{ty^2}-1)(e^t-1)^s
 =
 y^L\left({1+ty\over y}\right)^j
 (e^{ty^2}-1)(e^t-1)^s.                          \tag{2.1}
\]

Increasing \(j\) by one and lowering first depth by one is therefore one
translation along the same coefficient string.  The old-row correction
of Note 1324 is filtered and is built from the translation-invariant
split row

\[
                         (U_S,U_R,U_H)             \tag{2.2}
\]

of Note 1274.  The terminal rational correction is applied once after the
complete string has reached the finite wall.  Hence simultaneous shifts
of column index and depth commute with the corrected tail map.  A finite
matrix commuting with this unilateral shift is upper triangular Toeplitz.

Reflection exchanges the two exponential strings but leaves the split
unit row (2.2) and the rational terminal chart unchanged after the
declared parity normalization.  Therefore the normalized Toeplitz unit is
common to the plus and minus blocks.

This gives the structural identity

\[
              B_s=d_s\,U_s(N),\qquad U_s(0)=1,    \tag{2.3}
\]

where \(N\) is the nilpotent unilateral shift on \(2s-1\) cells and
\(d_s=\pm q\,s!\,S(q-1,s)\) is the common raw diagonal.

## 3. The remaining quantitative form

Write

\[
                         U_s(z)=1+\sum_{k<2s-1}u_{s,k}z^k.           \tag{3.1}
\]

The exact final input for PAS is now:

> **COMMON TAIL UNIT BOUND.**  The collected split recursion represents
> \(U_s\) and \(U_s^{-1}\), through degree \(2s-2\), by words in the unit
> alphabet of Note 1286 whose total exponent and truncation order are
> \(O(s^2)\).  Consequently
> \[
> \log\|U_s\|_1+\log\|U_s^{-1}\|_1=O(s^2).        \tag{3.2}
> \]

Unlike a generic inverse-minor estimate, (3.2) does not multiply an
\(O(s^2)\) corrected-column cost by the \(O(s)\) tail dimension.  It uses
one reciprocal unit series.

The shift commutation proves the Toeplitz reduction (2.3).  What remains
to make (3.2) completely formal is to write the terminal application of
the rational chart as a coefficient functional on the collected word,
before expanding paths.  Notes 1274 and 1286 already contain the required
alphabet and exponent ledger; the missing line is the explicit formula
for this one-variable symbol \(U_s(z)\).

## 4. Exact regression

The characteristic-zero endpoint checker now:

1. column-normalizes the tail block;
2. asserts the Toeplitz equalities;
3. computes its inverse; and
4. asserts equality of the normalized plus and minus blocks.

Run

    python tools/check-general-endpoint-reflection-blocks.py 2 5 --exact-witness
    python tools/check-general-endpoint-reflection-blocks.py 3 7 --exact-witness
    python tools/check-general-endpoint-reflection-blocks.py 4 9 --witness-matrix

The first two checks expose the coefficients (1.1)--(1.2); the third
asserts Toeplitz and parity agreement modulo a good prime.  They support,
but do not replace, the collected-symbol formula required in Section 3.
