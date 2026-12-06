# Note 1975. Scalar Jacobi cones fail, and the local block gate is only sufficient

## 1. Two exact counterexamples to the scalar chamber

For the uncorrected contiguous kernel `F_K`, let `H_j` be its leading
Hankel determinants and write the monic formal recurrence

\[
 xp_j=p_{j+1}+\alpha_jp_j+\beta_jp_{j-1},\qquad
 \beta_j={H_{j+1}H_{j-1}\over H_j^2}.                       \tag{1.1}
\]

The sufficient scalar chamber proposed in Note 1974 is not universal.
At `n=10,K=10`,

\[
 \beta_2=
 {7753930747442149030323617906037\over
  2505897202372988834301018453316}>0.                       \tag{1.2}
\]

At `n=5,K=7`,

\[
 \alpha_0={\mu_1\over\mu_0}={16625\over1506}>7=K.          \tag{1.3}
\]

Thus neither scalar condition `beta_j<0` nor `alpha_j<K` can be used as
an invariant domain.  The positive-diagonal-plus-skew theorem of Note
1974 remains valid as a conditional linear-algebra statement, but it
does not apply throughout the arithmetic family.

## 2. Pair the Jacobi coordinates

Put

\[
 C_d(K)=I-{1\over K}J_d(K)=A_d(K)^{-1}A_d(K-1)              \tag{2.1}
\]

and group consecutive coordinates `(0,1),(2,3),...`.  This writes `C`
as a block-tridiagonal matrix with `2 x 2` diagonal blocks `C_r` and
nearest-neighbour blocks `U_r,L_r`.

The scalar failures can be absorbed inside a pair.  A real `2 x 2`
matrix `C_r` admits a positive definite solution of

\[
 C_r^TP_r+P_rC_r=I_2                                      \tag{2.2}
\]

exactly when it is positive stable; equivalently,

\[
 \operatorname{tr}C_r>0,\qquad\det C_r>0.                  \tag{2.3}
\]

Both blocks satisfy (2.3) in each scalar counterexample above, despite
(1.2) or (1.3).  Pairing is therefore less restrictive on those two
examples, but it is not universal.  At `(n,K,d)=(4,4,4)`, the second
diagonal block (coordinates `2,3`) has

\[
 \operatorname{tr}C_1={38919\over48880}>0,
 \qquad
 \det C_1=-{727\over391040}<0.                              \tag{2.4}
\]

Thus no positive definite `P_1` can make (2.2) hold for that block.
This exact counterexample rules out the local block construction as a
uniform route.

## 3. A rigorous but non-universal block-comparison lemma

More generally, suppose `P_r>0` and define

\[
 D_r=P_rC_r+C_r^TP_r,qquad \lambda_r=\lambda_{\min}(D_r)>0. \tag{3.1}
\]

Choose positive block scales `t_r` and put

\[
 E_r=t_rP_rU_r+t_{r+1}L_r^TP_{r+1}.                         \tag{3.2}
\]

Form the scalar symmetric tridiagonal comparison matrix

\[
 R_{rr}=t_r\lambda_r,qquad
 R_{r,r+1}=R_{r+1,r}=-\|E_r\|_2.                            \tag{3.3}
\]

Then

\[
 \boxed{R>0\quad\Longrightarrow\quad
 G C+C^TG>0,qquad G=\operatorname{diag}(t_rP_r).}           \tag{3.4}
\]

Indeed, for a block vector `x`, Cauchy--Schwarz bounds each cross term
by `2||E_r|| ||x_r|| ||x_(r+1)||`, leaving exactly the quadratic form
of `R` in the block norms.

Consequently, for every `a,b>0`,

\[
 G(aI+bC)+(aI+bC)^TG=2aG+b(GC+C^TG)>0.                     \tag{3.5}
\]

Hence `aI+bC` is positive stable and

\[
 \det(aI+bC)>0.                                             \tag{3.6}
\]

This proves value positivity of the contiguous pencil; unlike the
false monomial-coefficient cone, it does not claim that every mixed
coefficient is positive.

## 4. What this sufficient gate would imply where it applies

Equation (2.1) gives

\[
 \det A_d(K-1)=\det A_d(K)\det C_d(K).                      \tag{4.1}
\]

If the block gate (3.4) holds for every integer `K>=n`, then
`det C_d(K)>0`, so the base Hankel orientation is unchanged under every
contiguous step.  Note 1971 already proves the desired orientation for
sufficiently large `K`.  Descending by (4.1) would then prove it for all
`K>=n`.  Equation (3.6) simultaneously proves every positive
contiguous mixture, including the actual `(a,b)=(26,33)` ray.

However, (2.4) shows that this cannot be the universal replacement
lemma.  The correct next test is global: for even `d`, seek a full
positive metric `G` with

\[
 GC_d(K)+C_d(K)^TG>0,                                      \tag{4.2}
\]

equivalently prove that the complete matrix `C_d(K)` is positive
stable.  For `d=4` this can be attacked exactly by the quartic Hurwitz
determinants.  The full matrix at `(4,4,4)` remains a viable test case
even though its lower local block fails.  Hence local block stability
is not necessary for the global Lyapunov property.

Run

    python tools/check-note1975-block-jacobi-gate.py
