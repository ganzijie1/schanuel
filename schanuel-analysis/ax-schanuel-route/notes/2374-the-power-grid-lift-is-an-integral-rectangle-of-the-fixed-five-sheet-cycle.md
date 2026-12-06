# The power-grid lift is an integral rectangle of the fixed five-sheet cycle

The finite Hermite lift of the five-sheet packet does not require a new
two-variable family of dilogarithm arguments.  It is the integral external
rectangle of the one fixed rational packet.

Let `F` denote the fixed five-sheet flattened cycle of Notes 2331--2342.
Its four non-cusp Rogers correction is
\[
 C(F)=-ab,
 \qquad a=\log2,quad b=\log3,                    \tag{1}
\]
and its deck mixed boundary is cancelled by the cusp Tate square.

For positive integers `m,n`, define the power-grid lift
\[
 F_{m,n}:=\sum_{1\leq i\leq m\atop1\leq j\leq n}F_{i,j},       \tag{2}
\]
where every `F_(i,j)` is a labelled copy of the same rational five-sheet
cycle.  Then
\[
 C(F_{m,n})=-mnab.                                \tag{3}
\]
This is exactly the power-Legendre target because
\[
 \eta_{a_m}=m\eta_3,qquad \eta_{b_n}=n\eta_2,
 \qquad
 4\eta_{a_m}\eta_{b_n}=mnab.                      \tag{4}
\]

## 1. Integral edge and cell maps

With forward differences in the multiplicity indices,
\[
\begin{aligned}
 \Delta_mF_{m,n}&=\sum_{j=1}^nF_{m+1,j},\\
 \Delta_nF_{m,n}&=\sum_{i=1}^mF_{i,n+1},\\
 \Delta_m\Delta_nF_{m,n}&=F_{m+1,n+1}.
\end{aligned}}                                    \tag{5}
\]
Thus the two edges have multiplicities `n` and `m`, while the mixed cell
has coefficient exactly `1`.  On corrections,
\[
 \Delta_m(-mnab)=-nab,quad
 \Delta_n(-mnab)=-mab,quad
 \Delta_m\Delta_n(-mnab)=-ab.                    \tag{6}
\]

Inside the final cell of (5), the deck mixed boundary of the four
non-cusp sheets is `-T^2` and the cusp contributes `+T^2`.  Hence the Tate
square closes cell by cell before summing the rectangle.  No division by
`m` or `n` occurs.

## 2. Chain-level consequence

The rectangular difference matrix has only Smith invariants `1` (Note
2351).  Therefore (2)--(5) provide a primitive integral chain map from the
power-parameter grid to the fixed five-sheet deck square:

- the vertex value is the `mn` multiple of the fixed period;
- the two boundary columns are the new row and new column;
- the mixed column is one fixed five-sheet cell;
- adjacent Ferrers rectangles differ by one unit cell.

Combining this with Note 2373 identifies its associated-graded Legendre
image with the vertex/two-edge/cell Newton symbol.  Combining it with Note
2372 shows that all complementary two-column positions are reached by
unit Ferrers flips.  Consequently the five-sheet border introduces no
additional cubic lattice cost; its multiplicity matrices are primitive.

The remaining analytic task is no longer a chain-map existence problem.
It is the quantitative two-column smallness estimate: prove that the
compound Hermite determinant pays at most two copies of the scalar Cauchy
deficit, uniformly over the Ferrers family.  The arithmetic side available
to meet that estimate is `d_(M-1)d_M` from Note 2371.

Checker: `tools/check-note2374-five-sheet-rectangle-lift.py`.
