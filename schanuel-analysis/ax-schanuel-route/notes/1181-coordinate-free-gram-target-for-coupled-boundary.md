# Coordinate-free Gram target for the coupled boundary determinant

The all-(s) lower block is already known:

\[
\operatorname{rank}L_-=RB-F_s.
\]

For the old layer (L_j) and current layer (C_s), the only missing
statement is equality in the structural upper chain

\[
RB-F_s+j(R-2),\qquad
RB-F_s+s(R-2)+2s.
\]

Rather than choosing a potentially singular Ferrers coordinate minor, let
(P_j) be the full old-prefix matrix and (C_j) the next layer.  Over the
ordered real field define

\[
\Pi_j=I-P_j^T(P_jP_j^T)^{-1}P_j,
\qquad
\Gamma_j=C_j\Pi_jC_j^T.
\]

Then

\[
\operatorname{rank}\Gamma_j
 =\operatorname{rank}(C_j|_{\ker P_j}),
\]

and the desired old-layer equality is equivalent to
\(det\Gamma_j>0).  Cauchy--Binet gives

\[
\det\Gamma_j
 =\frac{\displaystyle\sum_{|K|=\operatorname{rows}(P_j+C_j)}
          \det(P_j+C_j)_K^2}
        {\det(P_jP_j^T)}.                         \tag{1}
\]

Thus the coupled problem is coordinate-free: actual quotient pivots merely
select one nonzero Plücker coordinate, while the Gram numerator sums all of
them and cannot suffer sign cancellation.  The all-order proof can therefore
target one maximal associated-graded Plücker coordinate, without requiring
that the same Ferrers rows work at every page.

The remaining algebraic statement is:

> **Coupled Plücker leading-coordinate lemma.** In the Rees filtration of
> (P_j+C_j), at least one maximal-weight Plücker coordinate has a nonzero
> confluent-Vandermonde coefficient after the corrected triangular-jet and
> old-boundary eliminations.

The reciprocal-factorial/Ferrers sign theorem controls each surviving
coordinate once its matching is identified.  The page-four and page-five
actual-pivot computations show that the relevant coordinate can change with
(j), but (1) makes that change harmless.  This is the cleanest all-order
formulation of the local nondegeneracy needed by the Ax--Schanuel route.

