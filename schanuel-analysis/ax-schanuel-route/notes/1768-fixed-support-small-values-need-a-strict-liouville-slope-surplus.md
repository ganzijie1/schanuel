# Note 1768. Fixed-support small values need a strict Liouville-slope surplus

## 1. Verdict

There is a complete quantitative theorem for the genuinely fixed
finite-dimensional problem.  Suppose the projective radial direction is
algebraic, the coefficients lie in one fixed number field, the Laurent
support is a fixed set \(U\), and the additive degree is at most \(M\).  Put

\[
                         N=|U|(M+1).                              \tag{1.1}
\]

Then either of the following forces a fixed polynomial to lie exactly in the
additive-line ideal:

1. its first \(N\) radial derivatives at one point are smaller than an
   explicit inverse-Wronskian constant times the Liouville lower bound for
   its coefficients;
2. its values at one fixed unisolvent block of \(N\) radial points satisfy
   the analogous inverse-interpolation-matrix inequality.

In logarithmic form the required inequality is

\[
 \boxed{S>dH+\log\kappa,}                                      \tag{1.2}
\]

where \(d\) is the coefficient-field degree, \(H\) bounds the heights of
the restricted coefficients, and \(\kappa\) is the relevant analytic
condition number.  For \(N\) quasi-uniform points of spacing \(h\) coalescing
at one centre,

\[
                         \log\kappa=(N-1)\log(1/h)+O(1).          \tag{1.3}
\]

This result does not close the present Schanuel route.  Its arithmetic
hypotheses occur only after algebraic projective direction and a fixed
coefficient field have been obtained.  More decisively, the current Hermite
packets have growing support and degree, and their available height and
putative smallness both have the same \(T\log T\) scale without a proved
strict leading-constant surplus.

## 2. Algebraic-direction normalization

Assume

\[
 a=a_1\alpha,\qquad
 \alpha=(1,\alpha_2,\ldots,\alpha_n)
       \in\overline{\mathbf Q}^{\,n},                              \tag{2.1}
\]

and the entries of \(\alpha\) are \(\mathbf Q\)-linearly independent.  On
the algebraic additive line use the coordinate \(z=X_1\), so

\[
 (X_1,\ldots,X_n)=(z,\alpha_2z,\ldots,\alpha_nz).                \tag{2.2}
\]

For a fixed finite \(U\subset\mathbf Z^n\), write

\[
 F(X,Y)=\sum_{u\in U}P_u(X)Y^u,qquad \deg P_u\le M,             \tag{2.3}
\]

and restrict it to the line:

\[
 Q_u(z)=P_u(z,\alpha_2z,\ldots,\alpha_nz)
       =\sum_{j=0}^{M}c_{u,j}z^j.                                \tag{2.4}
\]

Set

\[
 \beta_u=u\cdot\alpha,
 \qquad
 g_F(z)=\sum_{u\in U}Q_u(z)e^{\beta_uz}.                         \tag{2.5}
\]

The \(\beta_u\) are pairwise distinct.  Moreover

\[
 F\in I(L_a)\overline{\mathbf Q}[X,Y^{\pm1}]
 \quad\Longleftrightarrow\quad
 c_{u,j}=0\text{ for every }u,j.                                \tag{2.6}
\]

If the coefficients of \(F\) and the \(\alpha_i\) lie in a number field
\(K\), so do all \(c_{u,j}\).  If each coefficient of the chosen affine
representative of \(F\) has height at most \(H_0\), elementary height
inequalities give the safe bound

\[
 h(c_{u,j})\le
 C_{n,M}\left(H_0+1+M\sum_{i=2}^{n}h(\alpha_i)\right).           \tag{2.7}
\]

One may take, for example, \(C_{n,M}\) proportional to the number
\({M+n\choose n}\) of possible monomials.  It is cleaner below to denote
the right-hand bound simply by \(H\).  A sharper projective-height estimate
requires choosing a representative with controlled unit normalization; the
absolute-value assertion cannot be made from projective height alone.

## 3. The exact confluent determinant

Order the \(N=|U|(M+1)\) functions

\[
                         z^je^{\beta_uz}
 \qquad(u\in U,\ 0\le j\le M).                                 \tag{3.1}
\]

Let \(W(z_0)\) be their Wronskian matrix, with rows indexed by derivative
orders \(0,\ldots,N-1\).  The standard confluent Vandermonde evaluation is

\[
 \det W(z_0)=
 e^{(M+1)(\sum_{u\in U}\beta_u)z_0}
 \left(\prod_{u\in U}\prod_{j=0}^{M}j!\right)
 \prod_{u<v}(\beta_v-\beta_u)^{(M+1)^2},                         \tag{3.2}
\]

up to the sign determined by the column order.  It is nonzero at every
\(z_0\).

Consequently an exact zero of order at least \(N\) at one point forces
\(g_F\equiv0\), hence (2.6).  The number \(N\) is the natural sharp
dimension threshold: the solution space of the constant-coefficient
differential equation

\[
                         \prod_{u\in U}(D-\beta_u)^{M+1}g=0       \tag{3.3}
\]

has dimension \(N\).

## 4. A quantitative fixed-jet theorem

Fix the displayed complex embedding \(K\hookrightarrow\mathbf C\), let
\(d=[K:\mathbf Q]\), and put

\[
                         \kappa_J(z_0)=\|W(z_0)^{-1}\|_\infty.   \tag{4.1}
\]

### Theorem 4.1

Suppose \(h(c_{u,j})\le H\) for every restricted coefficient.  If

\[
 \max_{0\le r<N}|g_F^{(r)}(z_0)|
 <\kappa_J(z_0)^{-1}e^{-dH},                                    \tag{4.2}
\]

then \(F\in I(L_a)\overline{\mathbf Q}[X,Y^{\pm1}]\).

### Proof

Let \(c=(c_{u,j})\) and
\(y=(g_F(z_0),\ldots,g_F^{(N-1)}(z_0))\).  Then

\[
                         y=W(z_0)c,
 \qquad
                         \|c\|_\infty\le\kappa_J(z_0)\|y\|_\infty.
                                                                  \tag{4.3}
\]

If \(c_{u,j}\ne0\), the product formula and the definition of absolute
logarithmic height give

\[
                         |c_{u,j}|\ge e^{-d h(c_{u,j})}\ge e^{-dH}.
                                                                  \tag{4.4}
\]

Equations (4.2)--(4.4) are incompatible unless \(c=0\).  Now use (2.6).
\(\square\)

The theorem is scale-sensitive.  Multiplying \(F\) by a tiny rational
number makes all its values tiny and raises its affine coefficient height.
Thus one must use a primitive integral representative with a controlled
archimedean/unit normalization, or retain the actual affine height term in
(4.2).  Projective normalization by itself does not choose an absolute
scale.  “Arbitrarily small” without such a normalization has no content.

## 5. Values at accumulating radial points

For distinct points \(z_1,\ldots,z_N\), define the evaluation matrix

\[
 A(\mathbf z)_{k,(u,j)}=z_k^je^{\beta_uz_k}.                    \tag{5.1}
\]

Whenever \(A(\mathbf z)\) is invertible, put

\[
                         \kappa_V(\mathbf z)=\|A(\mathbf z)^{-1}\|_\infty.
                                                                  \tag{5.2}
\]

Exactly the same proof gives:

### Theorem 5.1

If \(h(c_{u,j})\le H\) and

\[
                         \max_k|g_F(z_k)|
 <\kappa_V(\mathbf z)^{-1}e^{-dH},                               \tag{5.3}
\]

then \(F\) lies in the additive-line ideal.

For any infinite sequence with a finite accumulation point, one can select
\(N\) terms for which \(A\) is invertible.  Otherwise all evaluation rows
would span a proper subspace of \(\mathbf C^N\); a nonzero exponential
polynomial would vanish on the whole sequence and hence identically, contrary
to (3.2).

There is also a useful coalescing form.  Let

\[
                         z_k=z_0+h\xi_k,                           \tag{5.4}
\]

where the \(\xi_k\) are fixed and distinct.  Divided differences converge
to the derivative rows of \(W(z_0)\).  Therefore, as \(h\to0\),

\[
                         \kappa_V(\mathbf z)\le C|h|^{-(N-1)}     \tag{5.5}
\]

for a constant depending on the fixed diagram.  Hence the explicit
sufficient logarithmic inequality is

\[
 -\log\max_k|g_F(z_k)|
 >dH+(N-1)\log(1/|h|)+O_{U,M,\alpha,\xi,z_0}(1).                 \tag{5.6}
\]

For arbitrary clustered nodes, a cruder determinant/adjugate bound charges
the complete pairwise separation product.  No spacing-free finite-sample
bound is possible: even \(\sin(\Lambda z)\) has arbitrarily many prescribed
real zeros as its frequency grows.

## 6. What Turan--Nazarov contributes

The Turan--Nazarov inequality is an analytic propagation theorem.  In its
basic form, for an exponential polynomial on a real interval \(B\) and a
measurable \(E\subset B\), it bounds

\[
 \sup_B|g|
 \le e^{|B|\max\operatorname {Re}\beta_u}
      \left({C|B|\over |E|}\right)^{N-1}\sup_E|g|,              \tag{6.1}
\]

with the standard confluent extension to polynomial coefficients.  Nazarov
also bounds the local number of complex zeros in terms of the number of
frequencies and their size.  Friedland--Yomdin replace \(|E|\) by a metric
span which can be positive for a sufficiently dense finite set.

These results can turn smallness on a thick or sufficiently dense sample set
into a uniform upper bound, and then into jet bounds by a Cauchy or Bernstein
estimate.  They do not change the final arithmetic gate: after propagation,
one still needs the strict Liouville inequality (1.2).  A zero-count theorem
cannot convert a nonzero tiny value into zero.

Primary sources are Turan's
[*On a new method in the analysis with applications*](https://www.dml.cz/manakin/handle/10338.dmlcz/133455),
Nazarov's
[*Local estimates for exponential polynomials*](https://www.mathnet.ru/eng/aa397),
and Friedland--Yomdin's discrete refinement
[*An observation on the Turan--Nazarov inequality*](https://arxiv.org/abs/1107.0039).

## 7. Why the Subspace Theorem does not improve the threshold

At the algebraic jet centre \(z_0=0\), all entries of \(W(0)\) are
algebraic.  Applying the Subspace Theorem to varying integral coefficient
vectors is possible in principle, but unnecessary: because \(W(0)\) is a
square invertible algebraic matrix, the elementary product-formula bound
(4.4) is effective and stronger for this finite problem.

At a genuine radial value point \(z=q a_1\), the interpolation coefficients

\[
                         z^je^{\beta_uz}=(qa_1)^je^{q(u\cdot a)} \tag{7.1}
\]

are generally transcendental.  Schmidt's theorem requires algebraic linear
forms at the relevant places, so it cannot be applied to (7.1).  Passing to
the relation function field does not create a selected-complex-place product
formula.  This is the same obstruction isolated in Note 1659.

See Schmidt's original arithmetic framework in
[*On heights of algebraic subspaces and diophantine approximations*](https://annals.math.princeton.edu/1967/85-3/p04)
and [*Norm form equations*](https://annals.math.princeton.edu/1972/96-3/p06).

## 8. Philippon's criterion has a different output

Philippon's main criterion can contradict a hypothesized transcendence
degree \(k\) from a sequence of ideals generated by polynomials of degree
\(\delta\), height \(\sigma\), and strictly nonzero values at most
\(e^{-S}\), provided, in the favorable local-radius regime,

\[
                         S>C(\sigma+\delta)\delta^k.              \tag{8.1}
\]

For fixed support and fixed degree this again demands a strict linear
smallness-versus-height surplus.  But one polynomial normally has a
positive-dimensional zero set and does not supply Philippon's locally finite
ideal.  The criterion contradicts an entire auxiliary-ideal sequence; it
does not state that one small polynomial belongs to the additive-line ideal.

The source is Philippon,
[*Criteres pour l'independance algebrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0.pdf),
Theorem 2.11.  Notes 1279 and 1388 give the specialized four-parameter
ledger and the exact local-finiteness requirement.

## 9. Comparison with the present Hermite packets

The fixed-dimensional theorem would close the Note 1762 gap if one could
construct normalized \(F_T\) in one fixed space and prove, on one fixed
unisolvent sample block,

\[
 \begin{aligned}
 h(c_{u,j}(F_T))&\le H_T,\\
 -\log\max_k|F_T(\gamma_a(q_k))|
                 &>dH_T+\log\kappa_V+o(1).                       \tag{9.1}
 \end{aligned}
\]

Then Theorem 5.1 would force every sufficiently large \(F_T\) into the
additive ideal.  If at every level the normalized vector were known to be
non-additive, this would be an immediate contradiction.

The present construction does not establish (9.1):

1. the supports and degrees grow with the packet order, so \(N\), the
   coefficient space, and \(\kappa\) all change;
2. the algebraic direction and fixed arithmetic anchor are upstream gaps,
   so using the anchored coefficient field to prove them would be circular;
3. the available coefficient/inverse-height scale is \(O(T\log T)\);
4. the real Ferrers-edge statement \(\exp(-O_S(T\log T))\) is a conditioning
   or lower-edge cost, not a proved normalized upper bound with a strict
   leading constant beyond the Liouville cost;
5. even granting an upper smallness exponent \(S_T=O(T\log T)\), the known
   height has the same order, and no inequality

\[
                         S_T-dH_T-\log\kappa_T\longrightarrow+\infty
                                                                  \tag{9.2}
\]

   has been proved.

For a growing grid, the confluent determinant (3.2) also charges all
frequency differences.  A generic Liouville estimate for those algebraic
differences can contribute a quadratic number of pair terms; the structured
Ferrers determinant work is precisely what would have to compress this cost.
Full rank alone gives no such compression.

## 10. Exact frontier

| Input | Fixed \(U,M\) | Current growing Hermite packets |
|---|---|---|
| Exact order \(N\) zero | proves additive-ideal membership | \(N\) grows with the construction |
| Small \(N\)-jet block | closes if \(S>dH+\log\kappa\) | strict surplus unproved |
| Small \(N\)-point block | closes with interpolation condition number | nodes/support/condition number vary |
| Turan--Nazarov | propagates upper bounds | cannot supply arithmetic exactness |
| Subspace Theorem | redundant at algebraic jet centre | inapplicable to transcendental value forms |
| Philippon | can use a full locally finite ideal sequence | one packet equation is insufficient |

Thus the finite-dimensional version is solved, but it does not yet connect to
the existing asymptotic packets.  The minimal missing quantitative statement
is exactly (9.2), together with one fixed coefficient universe or a uniform
growing-support bound for \(\kappa_T\).  Neither is presently proved.

The checker `tools/check-fixed-support-small-value-threshold.py` verifies the
confluent-Wronskian product (3.2) in exact symbolic and rational packets.  It
checks only the finite determinant identity, not the missing Hermite surplus.
