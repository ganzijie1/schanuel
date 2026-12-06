# Unit Ferrers square flips saturate the two-column Pluecker lattice

This note proves the integral saturation statement internal to the Newton
resonance bicomplex.  It does not assume that the older coefficient-chart
Schur block of Note 1107 has already been transported to this model.

## 1. The unit square move

In the Newton basis, multiplication by `XY-1` has the four terms
\[
 (x_i y_j-1)v_{ij}+y_jv_{i+1,j}+x_iv_{i,j+1}+v_{i+1,j+1}. \tag{1}
\]
The mixed-cell coefficient is the unit `1`.  Hence interchanging two
adjacent horizontal/vertical steps of a Ferrers boundary changes the
leading complementary two-column coordinate by
\[
 e_{I'}-e_I                                      \tag{2}
\]
with coefficient `+1` (up to the declared exterior-order sign).  All
other terms lie lower in the Newton filtration.  Thus every elementary
square flip is unitriangular over `Z`, not merely invertible over `Q`.

## 2. Connectivity and saturation

Index complementary two-column positions by
\[
 \mathcal P_M=\{(i,j):0\leq i<j<M\}.              \tag{3}
\]
Adjacent square flips move one index by one without crossing the other.
The resulting graph is the adjacent-edge subgraph of the Johnson graph
`J(M,2)` and is connected.

Choose `(0,1)` as root.  Give every `(i,j)` the parent
\[
 \pi(i,j)=
 \begin{cases}
 (i-1,j),&i>0,\\
 (0,j-1),&i=0, j>1.
 \end{cases}                                      \tag{4}
\]
The root vector `e_(0,1)` together with
\[
 e_{(i,j)}-e_{\pi(i,j)}                            \tag{5}
\]
for all nonroot pairs is a `Z`-basis of
`Z^{binom(M,2)}`: ordered by distance from the root, its coefficient
matrix is unitriangular.  Therefore the Smith invariants of the augmented
flip matrix are all `1`.

Consequently the full Ferrers family generated from one seed coordinate
by unit square flips is saturated and equals the complete complementary
two-column Pluecker lattice.  Combining this with Note 2371, its relative
Fitting content is exactly
\[
 d_{M-1}d_M.                                      \tag{6}
\]

## 3. Nonvanishing and signs

Note 1106 proves for arbitrary increasing row and column indices that
\[
 (-1)^{h(h-1)/2}
 \det\left({1\over(r_i+c_j)!}\right)>0.           \tag{7}
\]
Thus, once an analytic Ferrers coordinate is identified with the
reciprocal-factorial kernel, it is nonzero and its column-sorting sign is
known.  Formulae (2)--(5) add the missing integral statement: moving among
Ferrers coordinates introduces no hidden index.

For the **new Newton resonance bicomplex**, successor transport is
automatic because `X` and `Y` are actual multiplication operators in the
interpolation algebra.  For the older coefficient-chart quotient of Note
1107, its ITL, radial-saturation, and top-face-strictness hypotheses remain
separate unproved obligations.  The remaining bridge is therefore:

> construct a filtered integral comparison from the analytic
> Hermite--Ferrers complex to the Newton resonance bicomplex whose
> associated-graded map sends the two flattening edges and mixed Tate cell
> to (1).

After that comparison, (6)--(7) give both primitive saturation and
nonvanishing with the controlled sign.

Checker: `tools/check-note2372-unit-ferrers-pluecker-saturation.py`.
