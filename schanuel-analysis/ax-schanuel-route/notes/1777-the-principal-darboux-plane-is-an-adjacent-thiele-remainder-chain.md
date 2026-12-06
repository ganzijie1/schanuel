# Note 1777. The principal Darboux plane is an adjacent Thiele remainder chain

## 1. Result

The principal-symbol recurrence left open in Note 1774 is an adjacent
Thiele/continued-fraction transform.  If `R=f/g` is the ratio of the two
leading first-column functions and the next pivots are `q,q+1`, then the
lower component after the rank-one Darboux step is, up to nonzero endpoint
factors,

\[
 R(t)-R(q)-(t-q)(R(q+1)-R(q)).                        \tag{1.1}
\]

Thus an affine residual ratio forces exactly the extra cancellation in
the even-step lower-left slot found in Note 1774.  After division by the
nodal quadratic `(t-q)(t-q-1)`, the next filtration coefficient is the
next divided-difference/Thiele coefficient.  Two steps alternate a ratio
and its reciprocal, which is the promised fixed-dimensional
continued-fraction state.

This identifies the exact all-depth obstruction.  After positive gauges
and explicit node-collision squares are removed, let `J_h` be the new
two-step affine (Jacobi) coefficient.  The Primitive triangular carry
lemma follows from

\[
 \boxed{J_h(\alpha,b)>0\quad(\alpha>0, b>1)}.         \tag{1.2}
\]

The first two coefficients are

\[
 J_1=(b-1)(\alpha+1)^2+4\alpha,                       \tag{1.3}
\]

\[
 J_2=(b-1)(\alpha+1)^2(2\alpha+1)^2
      +12\alpha(2\alpha^2+1),                        \tag{1.4}
\]

so both are manifestly positive.  They are exactly the factors `A,B` in
Note 1770.  No all-depth closed formula or positive measure for `J_h` is
proved here; (1.2), not another unspecified matrix rank assertion, is the
remaining coefficient inequality.

## 2. Exact principal transfer matrix

Let

\[
 P=\begin{pmatrix}A&B\\C&D\end{pmatrix}
 =\bigl((f(q),g(q))^t,(f(q+1),g(q+1))^t\bigr),
 \qquad K=AD-BC.                                     \tag{2.1}
\]

For `z=t-q`, direct multiplication gives

\[
 P\operatorname {diag}(z,z-1)\operatorname {adj}P
 =\begin{pmatrix}
 zK+BC&-AB\\ CD&zK-AD
 \end{pmatrix}.                                      \tag{2.2}
\]

Apply the lower row to `(f(t),g(t))^t` and put `R=f/g`.  Since
`A/C=R(q)`, `B/D=R(q+1)`, and
`K/(CD)=R(q)-R(q+1)`, the result is

\[
 CDg(t)\{R(t)-R(q)-z(R(q+1)-R(q))\}.                 \tag{2.3}
\]

Equation (2.3) is an identity, not a numerical pattern.  It explains all
three features seen earlier:

1. the boundary state is rank one;
2. an affine principal ratio cancels identically in one parity;
3. the next state is controlled by one divided difference, hence one
   scalar continued-fraction coefficient rather than all weight
   allocations.

The upper row supplies the reciprocal chart when the lower remainder
vanishes.  Consequently two consecutive Darboux steps form a closed
projective `2 by 2` transfer, provided the first nonzero divided remainder
is retained.  This is the precise meaning of the residual affine pair in
Note 1774.

## 3. Christoffel factors and residual affine pairs

Put

\[
 \phi_j(t)=(t-j\alpha)(t-j\alpha-1).                 \tag{3.1}
\]

The pivot annihilation equations imply that every leading component whose
partner lies at strictly larger `Theta`-order acquires the corresponding
`phi_j`.  Removing all such forced factors leaves one of two projective
forms:

\[
 (\ell_h(t),c_h)^t,qquad
 (c'_h\phi_j(t),\ell'_h(t))^t,                       \tag{3.2}
\]

where the `ell` are affine.  Formula (2.3) toggles these two forms.  The
products of `phi_j(q)phi_j(q+1)` may change sign when `d alpha` crosses
one, but the residual affine coefficient carries the complementary
collision factor.  This is why the final expressions in Notes 1770 and
1774 contain even powers such as `(alpha^2-1)^2`.

For example, after the first update the exact principal pair is

\[
 \begin{aligned}
 f_1(t)&=-b(b-1)^2\phi_1(t),\\
 g_1(t)&=\alpha b(b-1)^2
 \{(\alpha(b-1)+b+1)t
   -\alpha^2(b-1)-\alpha b-1\}.
 \end{aligned}                                       \tag{3.3}
\]

Its next adjacent collocation determinant is

\[
 K_1=\alpha^2b^2(b-1)^4J_1>0.                        \tag{3.4}
\]

After the next two updates, direct principal-symbol transfer gives

\[
 K_3=4\alpha^{20}b^{20}(\alpha^2-1)^4(b-1)^{36}
       J_1^4J_2>0,                                   \tag{3.5}
\]

which is the fourth-layer leading coefficient of Note 1770.  Equations
(3.4)--(3.5) verify that the Thiele coefficient, rather than the signs of
individual allocations, is the positive object.

## 4. Relation to ECT and the exact remaining lemma

If the normalized Thiele coefficients `J_h` are positive, the residual
ratios have interlacing poles and zeros in the oriented projective chart.
Their adjacent collocation determinants then have the canonical sign, and
the principal plane lies in the strict ECT cell required by Note 1766.
Thus ECT is the geometric interpretation of (1.2), but it cannot be used
to assume (1.2): proving positivity of the continued-fraction coefficients
is exactly what shows that the `Theta`-initial degeneration remains in
that cell.

A complete proof can now close in either of two precise ways:

- derive a two-step recurrence
  `J_(h+1)=u_h J_h-v_h J_(h-1)` together with the required positive
  continuant minors; or
- represent `J_h` as a positive Christoffel--Darboux norm, for example
  `rho P_h^2+sum_k w_k P_k^2` with `rho,w_k>0`.

The first two cases already have the latter shape:

\[
 J_1=(b-1)(\alpha+1)^2+4\alpha,
\]

\[
 J_2=(b-1)((\alpha+1)(2\alpha+1))^2
      +12\alpha(2\alpha^2+1).
\]

The remaining task is therefore exactly the all-`h` positive-norm identity
for the divided-remainder coefficient.  No further multiallocation carry
state is needed.

## 5. Checker

`tools/check-principal-darboux-affine-transfer.py` verifies (2.2)--(2.3),
reconstructs the exact principal pairs at the first and third stages, and
checks (3.4)--(3.5) together with the positive forms (1.3)--(1.4).
