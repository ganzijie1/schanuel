# The Newton basis gives the exact four-level resonance operator

The filtered resonance morphism requested in Note 2363 is simply
multiplication by `XY-1` in the integral Newton interpolation basis.

For nodes `x_0,...,x_M` and `y_0,...,y_N`, put
\[
 \phi_i(X)=\prod_{h<i}(X-x_h),\qquad
 \psi_j(Y)=\prod_{k<j}(Y-y_k).                      \tag{1}
\]
These are monic polynomials, so the change from monomials to the Newton
basis is integral unitriangular.

## 1. Four-level action

Modulo the node polynomials,
\[
 X\phi_i=x_i\phi_i+\phi_{i+1},\qquad
 Y\psi_j=y_j\psi_j+\psi_{j+1},                     \tag{2}
\]
where the last successor is zero at the boundary.  Therefore
\[
\boxed{\begin{aligned}
(XY-1)(\phi_i\psi_j)
={}&(x_iy_j-1)\phi_i\psi_j\\
&+y_j\phi_{i+1}\psi_j
 +x_i\phi_i\psi_{j+1}
 +\phi_{i+1}\psi_{j+1}.
\end{aligned}}                                     \tag{3}
\]

The four terms in (3) are exactly:

1. the vertex resonance weight;
2. the first Legendre/flattening edge;
3. the second edge;
4. the mixed cell/Tate-square column.

Crucially, the mixed coefficient is the unit `1`.  The return factors that
appeared in Note 2363 have been absorbed into divided-difference/Newton
normalization, with their exact integral cost tracked by Note 2362.

## 2. Simultaneous confluence

Let `X_New,Y_New` be the lower bidiagonal matrices in (2).  The full filtered
operator is
\[
 \mathcal R^{\rm New}_{M,N}=X_{\rm New}\otimes Y_{\rm New}-I. \tag{4}
\]
The Newton evaluation matrix `E` satisfies
\[
 E X_{\rm New}=\operatorname{diag}(x_i)E,            \tag{5}
\]
and similarly on the other axis.  Hence
\[
 \det\mathcal R^{\rm New}_{M,N}
 =\prod_{i,j}(x_i y_j-1),                            \tag{6}
\]
while modular node collisions remain as the nilpotent successor entries in
(2).

For the power nodes `x_i=2^i,y_j=3^j`, the checker verifies (3)--(6) and
recovers the `p=7` nullity four from Note 2359.

## 3. Structural advance

The same integral matrix now carries all previously separate ingredients:

- power-parameter resonance;
- interpolation/Hermite filtration;
- both Legendre monodromy edges;
- the mixed theta jet;
- the unit Tate-square symbol;
- simultaneous modular confluence for every prime.

What remains is to place (4) in the alternating cubical determinant line of
Note 2362 and compute its relative Fitting torsion, rather than its full
determinant (6).  The desired relative invariant should discard the bulk
vertex factors while retaining the unit mixed column and the promoted
Bocksteins.

Checker: `tools/check-note2364-newton-four-level-resonance.py`.
