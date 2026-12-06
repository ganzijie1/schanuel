# Note 1642. Tangency does not remove a first-order Roy--Waldschmidt determinant column

## 1. Question and answer

Keep the notation of Note 1640:

\[
 \lambda=\log b,\qquad \theta=e^{\alpha\lambda},
 \qquad P(\lambda,\theta)=0,
\]

with \(\alpha\) quadratic irrational and \(P\) fixed.  At the accuracy
used in Roy--Waldschmidt's Theorem 2.7, Liouville indeed forces

\[
                         P(\gamma _1,\gamma _2)=0.           \tag{1.1}
\]

Thus the two approximation errors have one tangent direction and one
quadratic Taylor remainder.  The question left open in Note 1640 was
whether this removes one first-order perturbation column from the
interpolation determinant behind their algebraic-subgroup theorem.

It does not.  A first-order determinant perturbation already contains
only **one replaced row (or column) at a time**.  Two coordinate errors
occur as a linear combination inside that single replacement.  Making
them tangent changes the replacement matrix, but does not raise its
order from \(e^{-V}\) to \(e^{-2V}\).  Even an additional argument which
forced a fixed second-order cancellation would improve only a constant,
whereas the critical approximation criterion needs an unbounded gain.

## 2. The exact logarithmic perturbation

Write \(u=\log\gamma _2\), choosing the branch near \(\alpha\lambda\),
and put

\[
 \delta_x=\gamma _1-\lambda,
 \qquad \delta_u=u-\alpha\lambda.                            \tag{2.1}
\]

If \(P_Y(\lambda,\theta)\ne0\), (1.1) gives

\[
 \delta_u=\rho\delta_x+O_P(\delta_x^2),
 \qquad
 \rho=-{P_X(\lambda,\theta)\over
              \theta P_Y(\lambda,\theta)}.                  \tag{2.2}
\]

Let \(mX^2-b_0X-a\) be the minimal polynomial used in Section 9 of
Roy--Waldschmidt.  Their two exact and algebraic logarithmic generators
are

\[
\begin{aligned}
 \eta_1^0&=(\lambda,\lambda,\alpha\lambda),
 &\eta_1&=(\gamma _1,\lambda,u),\\
 \eta_2^0&=(m\alpha\lambda,m\alpha\lambda,
             a\lambda+b_0\alpha\lambda),
 &\eta_2&=(m\alpha\gamma _1,m u,a\lambda+b_0u).
\end{aligned}                                                \tag{2.3}
\]

Consequently

\[
\begin{aligned}
 \eta_1-\eta_1^0
   &=\delta_x(1,0,\rho)+O_P(\delta_x^2),\\
 \eta_2-\eta_2^0
   &=\delta_x(m\alpha,m\rho,b_0\rho)+O_P(\delta_x^2).        \tag{2.4}
\end{aligned}
\]

For the orbit point indexed by \(s=(s_1,s_2)\), its logarithmic
displacement is therefore

\[
 \Delta z_s=\delta_x v_s+O_P(S\delta_x^2),
 \quad
 v_s=s_1(1,0,\rho)+s_2(m\alpha,m\rho,b_0\rho).               \tag{2.5}
\]

This is a one-parameter first-order displacement, but it is not zero;
nor is \(v_s\) independent of the row index \(s\).

## 3. The interpolation matrix ledger

In the linear group \(G=\mathbf G_a\times\mathbf G_m^2\), the local
model for the interpolation columns is

\[
 F_{i,j,k}(z_0,z_1,z_2)=z_0^i e^{jz_1+kz_2}.                \tag{3.1}
\]

Rows are indexed by an orbit point \(s\) and a jet order \(t\); up to
the standard projective normalizations their entries have the form

\[
 A_{(s,t),(i,j,k)}(\gamma)
   ={1\over t!}\,D_w^tF_{i,j,k}(z_s^0+\Delta z_s),           \tag{3.2}
\]

where \(w=(1,1,\alpha)\) is unchanged by the approximation.  Equations
(2.5) and (3.2) give the matrix expansion

\[
 A(\gamma)=A^0+\delta_x B+O_P(\operatorname{poly}(S,T)
                                      \delta_x^2),           \tag{3.3}
\]

with

\[
 B_{(s,t),(i,j,k)}={1\over t!}
 D_w^tD_{v_s}F_{i,j,k}(z_s^0).                              \tag{3.4}
\]

For any square minor of size \(N\),

\[
 \det A(\gamma)=\det A^0+\delta_x
       \operatorname {tr}(\operatorname {adj}(A^0)B)
       +O_P(\operatorname{poly}(N,S,T)\delta_x^2).           \tag{3.5}
\]

There is no consequence of \(P(\lambda,\theta)=0\) which makes the
trace in (3.5) vanish.  The relation produced (3.4); it did not say that
the tangent vectors \(v_s\) lie in the tangent space of the determinantal
zero locus selected later by the nonzero-minor argument.

The elementary evaluation minor already shows the obstruction.  On
any smooth curve with local coordinate \(x\), evaluate the columns
\(1,x\) at \(x\) and \(2x\):

\[
 A(x)=\begin{pmatrix}1&x\\1&2x\end{pmatrix},
 \qquad \det A(x)=x.                                       \tag{3.6}
\]

A tangent displacement \(x\mapsto x+\delta\) gives
\(\det A(x+\delta)-\det A(x)=\delta\).  One-dimensional tangency by
itself therefore has exactly first-order determinant effect.

## 4. Why there was no two-column saving to begin with

Without (1.1), write formally

\[
 A=A^0+\delta_x B_x+\delta_u B_u+O(\varepsilon^2).           \tag{4.1}
\]

The linear determinant term is

\[
 \delta_x\operatorname {tr}(\operatorname {adj}(A^0)B_x)
 +\delta_u\operatorname {tr}(\operatorname {adj}(A^0)B_u).  \tag{4.2}
\]

Both summands replace one row/column, not two.  Substitution of
\(\delta_u=\rho\delta_x+O(\delta_x^2)\) merely changes (4.2) to

\[
 \delta_x\operatorname {tr}
   (\operatorname {adj}(A^0)(B_x+\rho B_u))+O(\delta_x^2).   \tag{4.3}
\]

Thus the ambient proof did not pay one exponent of \(e^{-V}\) for each
coordinate error.  In Theorem 5.1 this is visible in the power
\((V/\log E)^r\): for Theorem 2.7 one already has \(r=1\).  The exact
points \(w,\eta_1^0,\eta_2^0\) span one complex direction, so the
analytic determinant estimate is already using a single transverse
smallness exponent.

## 5. Parameter consequence

The approximation enters Theorem 5.1 through

\[
                         C_1U\le V,                           \tag{5.1}
\]

while the critical zero-estimate balance remains

\[
                         S_0S^2\asymp T_0T^2.                 \tag{5.2}
\]

If one somehow proved that every relevant minor vanished to a fixed
order \(q\ge2\) in the curve parameter, (5.1) could at best be replaced
by \(C_1U\le qV+O(1)\).  Since \(P\) is fixed, its local multiplicity and
any such \(q\) are fixed.  This changes only the implicit constant in

\[
 V\asymp D^2h\sqrt{{h+\log D\over\log h+\log D}},            \tag{5.3}
\]

and leaves the normalized limit \(V/(D^2h)\) bounded away from zero at
fixed \(h\).  The algebraic-independence criterion needs a factor
\(q=q(D,h)\to\infty\), or an unbounded saving in (5.2).

The same conclusion holds at a singular point of the fixed curve:
normalization gives a one-parameter branch, and its ramification or
tangent-cone multiplicity is bounded in terms of the fixed polynomial
\(P\).  It cannot supply an unbounded order.

## 6. Geometric obstruction

The curve \(P=0\) is not stable under the two-parameter orbit used in
Theorem 2.7.  Its tangent relation at the anchor therefore does not
define an invariant subspace or algebraic subgroup on which all rows
can be differentiated.  The only curves for which this compatibility
could persist are precisely the additive/toric invariant exits already
isolated earlier; those special cases are excluded by the known
transcendence theorems.

Hence the proposed Taylor collision does **not** improve the
Roy--Waldschmidt exponent, even conditionally on (1.1).  A viable next
step must add genuinely new structure: an increasing-order osculation
valid across the whole orbit, or a zero estimate whose critical count
(5.2) is reduced by an unbounded factor.  Anchor tangency alone supplies
neither.

## References

- D. Roy and M. Waldschmidt, [*Simultaneous Approximation and Algebraic
  Independence*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/xq22667638726378.pdf),
  *Ramanujan Journal* **1** (1997), 379--430, Theorem 5.1 and Section 9.
- M. Waldschmidt, [*Approximation diophantienne dans les groupes
  algébriques commutatifs*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PPN243919689_0493__0_0.pdf),
  *J. Reine Angew. Math.* **493** (1997), 61--113, especially the
  effective algebraic-subgroup theorem used by Roy--Waldschmidt.
- Note 1640 for the critical parameter balance and the original tangent
  proposal.
