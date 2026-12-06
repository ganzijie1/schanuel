# The diagonal Euler adjoint does not remove terminal content

## 1. The tempting explicit duality

On the rank-three cylinder let

\[
B_V=\operatorname{span}_{K}\{X^\nu:|\nu_i|\leq V\},
\qquad
A=D_a=\sum_i a_iX_i\partial_{X_i}.
\]

In the Laurent monomial basis,

\[
A(X^\nu)=\lambda_\nu X^\nu,\qquad
\lambda_\nu=\nu\cdot a.                                  \tag{1.1}
\]

The rational independence of the \(a_i\) makes all \(\lambda_\nu\)
distinct.  In particular, \(A\) preserves the source box and is
self-adjoint for the coefficient pairing that makes the monomials
orthonormal.

Let

\[
\rho:B_V\longrightarrow H^0(C,\mathcal L_V)
\]

be restriction to the fixed counterexample curve.  The toric jet rows form
the block Krylov system

\[
\rho,\ \rho A,\ldots,\rho A^{T-1},                        \tag{1.2}
\]

while evaluation at the identity gives the anchor rows

\[
\epsilon,\ \epsilon A,\ldots,\epsilon A^S.                \tag{1.3}
\]

Because \(A^*=A\), reversing (1.2) looks like an explicit global
opposite-pivot construction.  This observation is correct over the
function field and for the unweighted coefficient pairing.  It is not an
integral height estimate for a terminal partial minor.

## 2. Ordinary and Hasse row lattices

Write

\[
r_s=\epsilon A^s,\qquad
r_s^{[\,]}=\frac{1}{s!}\epsilon A^s.                       \tag{2.1}
\]

The first family is the ordinary-derivative lattice; the second is the
divided Hasse lattice used by the analytic Cauchy estimate.  For any
selected set of Taylor orders

\[
I=\{s_1<\cdots<s_r\},
\]

the corresponding minors satisfy

\[
\det(r_{s_i}^{[\,]})
=\frac{\det(r_{s_i})}{\prod_{i=1}^r s_i!}.                 \tag{2.2}
\]

This scalar depends on the chosen terminal set.  It is therefore not the
determinant of one fixed change of lattice and cannot be discarded as a
unit after primitive saturation.

If the full Taylor window is \(\{0,\ldots,R-1\}\), let \(I^c\) be the
complement.  Then the exact identity

\[
\left(\prod_{s\in I}s!\right)
\left(\prod_{s\in I^c}s!\right)
=\prod_{s=0}^{R-1}s!                                      \tag{2.3}
\]

shows that passing to the opposite terminal line only transfers the
factorial weight to the complementary minor.  It does not remove it.

**THEOREM (adjoint-content conservation).**  The self-adjoint diagonal
Euler operator supplies a support-preserving opposite row over \(K\), but
for every integral completion of a terminal Hasse minor to the full Taylor
window, the selected and opposite factorial contents multiply to the
fixed full content (2.3).  Consequently self-adjointness alone cannot give
a one-sided terminal height bound smaller than the universal
ordinary/Hasse content.  Combined with the exact aligned computation of
note 269, this leaves the full factorial/confluent ledger critical.

### Proof

Self-adjointness follows immediately from (1.1).  Equation (2.2) follows
by scaling row \(s_i\) by \(1/s_i!\).  Applying the same calculation to
the complementary rows and multiplying gives (2.3).  Primitive
saturation may redistribute the valuations of these scalars between the
two complementary Pluecker coordinates, but the determinant of the full
Taylor comparison fixes their product.  Hence no choice of adjoint
complement can delete the total content. \(\square\)

## 3. The same conservation in Newton coordinates

The integral replacement for the power rows is the falling-factorial
basis

\[
(\lambda)_s=\lambda(\lambda-1)\cdots(\lambda-s+1).
\]

Its change from \(\lambda^s\) is unitriangular over \(\mathbb Z\), but
passing from ordinary to divided rows still divides by \(s!\).  At a
degree-one prime, the congruence

\[
\lambda^p\equiv\lambda\pmod{\mathfrak p}
\]

forces precisely the \(v_{\mathfrak p}(s!)\) divisibility needed to make
\((\lambda)_s/s!\) integral.  Note 292 proves that summing these valuations
recovers the universal factorial and no positive surplus.

Thus each of the following describes the same arithmetic content:

1. the Hasse denominators \(s!\);
2. the ordinary/Hasse complementary determinant (2.3);
3. the Newton/Bhargava factorial of the frequency set;
4. split-prime repetition of the Euler eigenvalues; and
5. the aligned confluent determinant computed in note 269.

Crediting any two of them as independent gains double-counts one
determinant line.

## 4. Consequence after the projection dichotomy

Note 318 removes every finite characteristic-order branch.  The remaining
rank-three counterexample is

\[
W=L_a\times C,
\]

with \(D_a\) generically transverse to \(C\).  Transversality makes the
curvilinear normal algebra and its socle pairing legitimate, but the
theorem above shows that its explicit adjoint does not solve the
arithmetic endpoint.

The surviving determinant must first be normalized by the complete
ordinary/Hasse and confluent content.  Schematically one needs

\[
\Delta_{\mathrm{cyl}}
=\Delta_{\mathrm{univ}}\,\Delta_{\mathrm{res}},            \tag{4.1}
\]

where \(\Delta_{\mathrm{univ}}\) contains the factorial and confluent
Vandermonde terms fixed by (2.3).  A proof of Schanuel through this route
must establish for \(\Delta_{\mathrm{res}}\) at least one genuinely new
property:

1. extra finite-place divisibility not forced by Newton integrality;
2. a smaller denominator-weight slope after all row rescalings;
3. smallness at additional coefficient-conjugate embeddings; or
4. a curve-specific reciprocity identity making its evaluation divisor
   trivial.

The diagonal Euler adjoint proves none of these.  It closes the
support-growth question and isolates the residual arithmetic question.

## 5. Revised operator target

Let \(\mathcal O_T(A,\rho)\) be the saturated row module generated by
\(\rho A^j\), \(0\leq j<T\), in the ordinary-derivative lattice.  Complete a
nonzero terminal anchor row to a full ordinary Taylor minor and divide
only by its exact universal determinant content.

**TARGET.**  Prove that the resulting residual complementary Pluecker line
has a positive-proportion saving in denominator weight, or matching
smallness at a positive proportion of its conjugate places.

This target is strictly stronger than primitive self-duality and strictly
weaker than a sublinear absolute height bound.  It is the operator form of
the normal-residual target in notes 315--318.
