# Boundary-compatible unit shears do not create scalable cross-sheet content

The global Pascal compression of Note 2306 destroys the augmented sign.
The minimal border-compatible alternative keeps every base column and adds
only an interior shear from one redundant column per sheet.

## 1. The shear module

Let `K_0` be Note 2304's block-diagonal four-sheet core of order `4r`.
Retain one extra raw column `e_lambda` on every sheet.  A transition of the
form
\[
 T=\begin{pmatrix}I_{4r}\\H\end{pmatrix}              \tag{1}
\]
gives
\[
 K_H=K_0+E H.                                         \tag{2}
\]
Because the unit base columns remain present, `H=0` is the all-order
nonzero signed packet, and small shears do not confuse the unique period
corner with the redundant interior columns.

The first bounded audit takes `H` cyclic and lets its four shift
coefficients range over `[-2,2]` for `r=1,2` and `[-1,1]` for `r=3,4`.
For every candidate it computes the exact rational `(A,B)`, clears their
joint denominator, removes their complete gcd, and only then evaluates
`|A log2 log3+B|`.

## 2. Exact bounded result

At `r=1`, the shear `(0,2,0,-2)` lowers
\[
 \log|L|:2.23473\longmapsto0.05307,                    \tag{3}
\]
but the value remains greater than one.  From `r=2` onward the zero shear is
the exact minimizer in the audited catalogs:
\[
\begin{array}{c|ccc}
r&2&3&4\\\hline
\min\log|L|&23.0525&72.4645&137.9086.
\end{array}                                            \tag{4}
\]
Nonzero shears can improve the rational root error while increasing the
primitive height; they do not produce a common-content surplus.

This is a bounded exclusion, not a theorem about arbitrary growing `H`.
It shows that cross-sheet coupling is not enough by itself: the transition
must possess a prime-dependent digit-reduction identity analogous to the
Catalan matrix.  Generic integer mixing only introduces additional endpoint
denominators.

## 3. Revised arithmetic target

The next transition should be designed from its reduction modulo `p`, not
from real-place interpolation.  It must satisfy:

1. a unit block-triangular boundary restriction, preserving Note 2304's
   augmented orientation;
2. an interior quotient with a fixed finite spectrum (the Catalan proof uses
   `0,+1,-1`);
3. a growing `p`-block factorization whose determinant supplies a quadratic
   common divisor;
4. rational endpoint labels compatible with the same quotient.

This is the concrete form of CSCT that remains capable of feeding the
arithmetic-zero step in the Ax--Schanuel route.

Scanner: `tools/scan-note2307-boundary-compatible-shears.py`.
