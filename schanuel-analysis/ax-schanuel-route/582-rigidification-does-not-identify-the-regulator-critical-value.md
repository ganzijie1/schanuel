# Rigidification does not identify the regulator critical value

## Status

`EXACT LOCAL CONSTANT AUDIT / ENDPOINT FIELD-OF-DEFINITION BARRIER /
CONDITIONAL VALUE CRITERIA`.

Under the conditional mixed-symbol construction of Note 577, let `s` be a
local regulator or normal-function lift after the declared algebraic
correction has been absorbed, so that

\[
                              \nabla s=-R\nu.               \tag{0.1}
\]

At the selected `Qbar`-generic point `b_0`, the primitive wedge residual has
an exact simple zero,

\[
                              R(b_0)=0,\qquad R'(b_0)\ne0.  \tag{0.2}
\]

Thus `nabla s(b_0)=0`.  This note asks whether canonical rigidification,
Deligne extension, a torsion or period condition, a two-point determinant,
or a theta lift can force the stronger conclusion `s(b_0)=0` modulo the
period lattice.

None of the standard operations does so.  Locally, the derivative equation
determines `s` only up to a flat constant.  Globally, an arithmetic
rigidification at an algebraic anchor fixes that constant, but its transport
to `b_0` is exactly an endpoint period.  Proving that this period lands in
the lattice is a new value theorem, not a consequence of the critical-point
condition.

## 1. The exact local normal form

Choose a local parameter `t` with `t(b_0)=0`, and choose a horizontal
analytic frame for the relevant coefficient line on a simply connected
disc.  Write

\[
                         R=t\,u(t),\qquad
                         \nu=v(t)\,dt,qquad u(0)v(0)\ne0. \tag{1.1}
\]

Equation (0.1) becomes

\[
                         \frac{ds}{dt}=-t\,u(t)v(t).       \tag{1.2}
\]

Hence every local lift has the form

\[
 \boxed{
 s(t)=c-\frac12u(0)v(0)t^2+O(t^3),}                     \tag{1.3}
\]

where `c` is an arbitrary flat constant, taken modulo the integral period
lattice in a Jacobian or regulator quotient.

### Proposition 1.1 (local constant no-go)

The map from solutions of (0.1) to the fibre at `b_0`,

\[
                              s\longmapsto s(b_0),          \tag{1.4}
\]

is a torsor under the flat fibre.  In particular,

\[
                              \nabla s(b_0)=0
                              \not\Rightarrow s(b_0)=0. \tag{1.5}
\]

Every value in the fibre occurs for a solution with the same derivative.

If the initial regulator representative is

\[
                              \nabla s=-R\nu+\alpha_{\rm alg},       \tag{1.6}
\]

then derivative-zero first requires either absorbing an exact algebraic
correction or proving that the corrected total one-form vanishes at `b_0`.
A nonzero algebraic one-form on the `Qbar`-curve cannot acquire an isolated
zero at the `Qbar`-generic point: it is either identically zero there or a
unit in the generic local ring.  Thus an algebraic correction does not
silently provide a second selected incidence.

## 2. Exact condition imposed by a rigidification

Let `z` be an algebraic ordinary point and let `PT_{z,b}` denote parallel
transport along a chosen path in the local system.  A rigidification fixes a
value `c_z` at `z`.  The transported value is

\[
 s(b_0)=PT_{z,b_0}(c_z)
       -\int_z^{b_0}PT_{b,b_0}\bigl(R(b)\nu(b)\bigr)       \tag{2.1}
\]

modulo the period lattice `Lambda_{b_0}`.

Therefore the exact necessary-and-sufficient condition for value-zero is

\[
 \boxed{
 PT_{z,b_0}(c_z)
 -\int_z^{b_0}PT_{b,b_0}(R\nu)
 \in\Lambda_{b_0}.}                                      \tag{2.2}
\]

Canonical rigidification supplies the first term.  It does not prove the
relative-period identity (2.2).

The field of definition is decisive.  If the variation, anchor, and
rigidification are defined over a number field `F`, then `c_z` is an
`Fbar`-defined de Rham or motivic datum.  The second term of (2.2) is a
period integral to the transcendental endpoint `b_0`; it is not an
`Fbar`-valued fibre coordinate.  Choosing

\[
 c_z=PT_{b_0,z}\int_z^{b_0}PT_{b,b_0}(R\nu)              \tag{2.3}
\]

would force value-zero, but makes the rigidification depend on the selected
endpoint.  It is not an arithmetic rigidification over `F` and is circular.

This gives a practical endpoint test: every claimed canonical constant must
be exhibited over a fixed field independent of `b_0`, and equality (2.2)
must be proved in the common Betti--de Rham or syntomic lattice.

## 3. Canonical rigidifications fix anchors, not critical values

The standard rigidifications in the present setting are along an algebraic
identity section, a boundary component, a tangential base point, or the
zero section of a Poincare biextension.  They have two useful properties:

1. their defining loci and constants can be defined over `F`; and
2. they remove the ambiguity of adding a global flat section, when the
   relevant monodromy invariants have also been killed.

Neither property relates an interior critical point to the zero section.
After rigidification, (1.3) has one fixed constant `c`, but it remains a
possibly nonzero constant.

There is a general functorial obstruction.  Any construction depending only
on `(E,nabla,nabla s)` and invariant under

\[
                              s\longmapsto s+h,qquad \nabla h=0,     \tag{3.1}
\]

cannot detect whether `s(b_0)` is zero.  A rigidification can break this
translation invariance only by adding endpoint-independent value data.  Its
success is then exactly the period statement (2.2), not a formal consequence
of (0.1).

An anti-involution illustrates the strength required.  If an `F`-defined
involution fixed `b_0` and acted by `s -> -s`, then `2s(b_0)=0`; in a vector
extension this gives zero, and in a Jacobian it gives two-torsion.  But a
nontrivial algebraic involution of an `F`-curve has a proper algebraic fixed
locus.  It cannot fix the `Qbar`-generic point `b_0`.  An involution chosen
using `b_0` again loses arithmetic descent.

## 4. Deligne extension does not impose an interior value

The canonical Deligne extension of a regular-singular connection across an
algebraic boundary chooses a logarithmic lattice and residue representatives
in a fixed strip.  It controls growth, monodromy, and which flat sections
extend.  It does not impose vanishing at an interior point.

Even in the favorable case where boundary growth and the absence of flat
invariants make the global inhomogeneous solution unique, uniqueness only
computes the constant in (1.3).  It does not make that constant zero.  With
a boundary anchor `zeta`, the value is still

\[
 s(b_0)=PT_{\zeta,b_0}s(\zeta)
       -\int_\zeta^{b_0}PT(R\nu),                         \tag{4.1}
\]

and value-zero is the additional equality between the limiting boundary
value and the relative period.

A Deligne extension would force zero only if the corrected section were
proved to lie in a subsheaf whose fibre at `b_0` is zero, for example an
algebraic twist by `-b_0`.  Such a twist is not defined over `F`: the
selected generic point is not an algebraic divisor over the coefficient
field.  Boundary extension theory therefore cannot manufacture it.

## 5. Torsion and period conditions are sufficient but independent

Let `N(b)` be the normal-function value represented by `s(b)`.  Then

\[
 N(b_0)=0
 \iff s(b_0)\in\Lambda_{b_0},                            \tag{5.1}
\]

and `N(b_0)` has order dividing `m` if and only if

\[
                              m s(b_0)\in\Lambda_{b_0}.    \tag{5.2}
\]

Equations (5.1)--(5.2) are genuine sufficient value conditions.  They do
not follow from `nabla s(b_0)=0`.

Indeed, suppose `N` is algebraically motivated over `F` in the arithmetic
sense of Note 579 and (5.2) holds at the `F`-very general point `b_0`.
The zero locus of `[m]N` is then `F`-defined, so it contains the generic
point only if `[m]N` vanishes identically.  Its infinitesimal invariant would
also vanish identically:

\[
                              m\nabla s=-mR\nu=0.           \tag{5.3}
\]

This contradicts the simple nonzero derivative of `R`.  Thus an arithmetic
torsion theorem at `b_0` would already eliminate the counterexample branch.
It is a possible exit, but not something generated by the critical point.

## 6. Two-point determinants remove the constant rather than determine it

Equation (1.3) gives the exact two-point expansion

\[
 s(z)-s(b_0)
 =-\frac12u(0)v(0)t(z)^2+O(t(z)^3).                      \tag{6.1}
\]

Thus the smallest value determinant is

\[
 \det\begin{pmatrix}1&s(z)\\1&s(b_0)\end{pmatrix}
 =s(b_0)-s(z)=O(t(z)^2).                                 \tag{6.2}
\]

The derivative-zero condition genuinely doubles the analytic contact of
the *difference*.  It gives no information about the common additive
constant because (6.2) is invariant under `s -> s+c`.

The same is true for every determinant built only from derivatives and
pairwise value differences.  It may improve a selected complex smallness
exponent, but cannot prove `s(b_0)=0`.  Moreover (6.2) contains the
transcendental endpoint and has no number-field norm.  Replacing `b_0` by an
algebraic proxy restores arithmeticity but loses the exact critical point;
the complete Hasse transport then pays the center-distance gain by Notes
568 and 570.

Adding one absolute value row from an algebraic rigidification does break
translation invariance.  The resulting determinant forces value-zero only
when its constant term is precisely the endpoint equality (2.2).  The
field-of-definition problem has been moved into that row, not solved.

## 7. Theta lifts preserve criticality but not divisor membership

Let `Theta` be a theta section on the Jacobian or biextension target.  Along
the normal function,

\[
                         d\,\Theta(N(b_0))
 =d\Theta_{N(b_0)}\bigl(\nabla N(b_0)\bigr)=0.            \tag{7.1}
\]

Thus a theta lift turns the regulator critical point into a critical point
of the pulled-back theta value.  It does not imply

\[
                              \Theta(N(b_0))=0.             \tag{7.2}
\]

Critical points of theta functions need not lie on the theta divisor.
Multiplication by a level, theta translation by a characteristic, and
Kummer or Poincare rigidification preserve the same distinction: they can
move or scale the value, but derivative-zero remains derivative-zero.

The exact sufficient theta condition is an `F`-defined divisor `D_Theta`
and a strict arithmetic lift satisfying

\[
 R(b)=0\quad\Longrightarrow\quad N(b)\in D_\Theta,        \tag{7.3}
\]

with membership in the zero section, or with an additional morphism from
`D_Theta` to that zero section.  Equation (7.3) is a new horizontal
incidence theorem.  If its pullback divisor contains the `F`-very general
point `b_0`, it contains the whole base curve; this is then the generic-zero
contradiction of Note 579.  Standard theta multiplication supplies no such
implication.

## 8. Exact exit conditions

The derivative identity (0.1) can be upgraded to value-zero only by one of
the following additional statements.

1. **Relative-period landing:** prove (2.2) in one common integral
   realization, with `c_z` defined over a fixed arithmetic field independent
   of `b_0`.
2. **Arithmetic torsion:** prove (5.2) for one fixed `m`; the generic-point
   argument then rules out the branch.
3. **Algebraic normal-function zero:** construct the `F`-motivated value
   object NF-W of Note 579 and identify its zero with `R=0`.
4. **Theta divisor incidence:** construct (7.3) over `F`, not merely a
   critical theta pullback.
5. **Endpoint-independent symmetry:** exhibit an `F`-defined symmetry whose
   fixed-value condition forces zero or torsion and whose fixed locus
   contains `b_0`; genericity shows that such a symmetry must act globally,
   not only at the selected point.

Each condition is a value theorem with controlled field of definition.
None follows from the local derivative identity.

## 9. Verdict

`PROVED`: a simple zero of `R` gives a quadratic critical expansion for the
regulator lift, but leaves `s(b_0)` as an arbitrary flat constant modulo
periods.

`PROVED`: canonical rigidification and Deligne extension can fix that
constant only at algebraic anchors or boundaries.  Value-zero at `b_0` is
then exactly the relative-period condition (2.2).  Choosing the constant at
`b_0` is nonarithmetic and circular.

`PROVED`: two-point determinants cancel the unknown constant and theta lifts
preserve criticality; neither forces zero.  Torsion, period landing, or an
`F`-defined theta/normal-function zero incidence would suffice, but each is
an additional arithmetic value theorem.

`OPEN`: construct one of the five endpoint-controlled value mechanisms in
Section 8.  The existing mixed-symbol identity supplies the correct
infinitesimal coefficient, not its integration constant.
