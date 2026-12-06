# The logarithmic conormal line is the correct pointed geometric object

Let `W` be the defect-one locus of a minimal counterexample in
`G_a^n x G_m^n`, and let `p=(a,y)`, `y=e^a`, be a smooth point of `W`.
Write
\[
 A=T_pW,\qquad
 E_y=\{(v,\operatorname {diag}(y)v):v\in\mathbb C^n\}.
\]
Here `dim A=n-1` and `dim E_y=n`. Put
\[
 s=\dim(A\cap E_y).
\]
Pure linear algebra gives
\[
 \dim(A^\perp\cap E_y^\perp)
 =2n-\dim(A+E_y)=1+s.
\]

The annihilator of the exponential tangent space has the explicit basis
\[
 \omega_i=\frac{dY_i}{Y_i}-dX_i,
 \qquad 1\le i\le n.
\]
Consequently:

* in the isolated transverse case `s=0`, there is a unique projective
  coefficient vector `[lambda_1:...:lambda_n]` such that
  \[
  \sum_i\lambda_i\omega_i\big|_{T_pW}=0;
  \]
* an `s`-dimensional tangent exceptional branch is equivalent to an
  `(s+1)`-dimensional family of logarithmic conormal combinations vanishing
  on `T_pW`.

This conormal line is the correct pointed geometric residual. It is defined
without claiming that Tate translates preserve `W`, and it cleanly records
the multiplicity that a Ferrers/Casimir symbol calculation may detect.

It also corrects the proposed division of labor. A nonzero Ferrers
determinant can prove that the finite jets of this Gauss/conormal degeneracy
are faithfully separated. It cannot prove that the algebraic relation
generators vanish at another Tate branch. The latter remains an arithmetic
comparison statement.

The forms `omega_i` are invariant under formal additive translations
`X_i -> X_i+k_i Z` at the differential level when `Z` is constant, because
`dX_i` is unchanged. This explains why first-order geometry looks compatible
with monodromy. The values of the equations are not invariant, however; the
gap from invariant conormal data to invariant ideals begins at order zero,
not at a missing determinant.

Hence a viable bridge must enrich the conormal line with a branch-labelled
value class (for example a relative period/normal-function extension class).
The geometric symbol controls its jets; the arithmetic realization must
control its value under deck translation. Treating either component alone
cannot close the proof.
