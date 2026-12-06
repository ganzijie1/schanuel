# Each chain branch has unit parity flags

The augmentation normal form of Note 1203 mixes the two collision branches.
The outer residual factors differ by one power of `w`, so the finite-wall
argument also needs a normalization that never mixes branches.  The required
unit minors are already present in parity rows.

## 1. Branch matrices

Write

\[
 U_m=P_{2m-1}=(2+z)^{m-1}(1+z)^m,
\qquad
 L_m=P_{2m}=(2+z)^{m-1}(1+z)^{m+1}.                \tag{1}
\]

Define the `s` by `s` integer matrices

\[
 C^+_{i,m}=[z^{2i-1}]U_m,
 \qquad
 C^-_{i,m}=[z^{2i}]L_m
 \quad(1\le i,m\le s).                              \tag{2}
\]

## 2. Unit parity-flag theorem

Both `C^+` and `C^-` are upper triangular with diagonal one.  Hence

\[
                         \det C^+=\det C^-=1.       \tag{3}
\]

Indeed, `deg U_m=2m-1` and `deg L_m=2m`, so entries below the diagonal
vanish; both polynomials are monic, so their diagonal entries are one.

More generally, for every terminal depth interval

\[
                         a\le m\le s,               \tag{4}
\]

the square submatrices using the matching terminal odd rows
`2a-1,2a+1,...,2s-1` in the upper branch and matching terminal even rows
`2a,2a+2,...,2s` in the lower branch are upper triangular with determinant
one.

Thus every arm-depth suffix has primitive, sign-controlled maximal minors in
each branch separately.  No division by `w` and no mixing of target defect
degrees is needed.

## 3. Consequence for the arm-tail ranks

The terminal coordinate tail in Note 1202 has size `2j+1`: it consists of
one unmatched branch coordinate at depth `s-j`, followed by `j` complete
upper/lower depth pairs.  The two terminal parity minors in (4) supply a
unit minor of size `2j` on the complete pairs.  Therefore, once the
finite-wall reduction identifies a coefficient block with this parity flag,
its rank is at least

\[
                         \min(2j,2s).                \tag{5}
\]

For the even attachment problem only `s` terminal current columns remain;
the same argument supplies the lower bound

\[
                         \min(2j,s).                 \tag{6}
\]

These are exactly the noninitial ranks observed in (4)--(5) of Note 1202.
The exceptional first block has a single unmatched coordinate and rank one.

Equations (5)--(6) are not yet unconditional rank equalities for the actual
quotient blocks: the pure Padé projection must still be shown to preserve
the indicated parity minors and to impose the one expected upper-bound
relation.  What is now proved is the difficult nonvanishing/sign part of the
candidate minors.  The remaining task is a support-preserving identification
of the finite-wall quotient with these branch flags.
