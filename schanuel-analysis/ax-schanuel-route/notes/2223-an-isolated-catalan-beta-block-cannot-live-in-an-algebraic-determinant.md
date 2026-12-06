# Note 2223. An isolated Catalan-beta block cannot live in an algebraic determinant

## 1. The algebraicity obstruction

Let \(K\subset\overline{\mathbf Q}\) be a number field and let
\(A\in M_N(K)\).  If \(L,R\) are matrices over a finite algebraic
extension of \(K\), every square block of \(LAR\) has algebraic entries
and algebraic determinant.

Let \(S=\log2\).  Lindemann--Weierstrass implies that \(S\) is
transcendental.  If \(q\in\overline{\mathbf Q}[X]\) is nonconstant and
\(q(S)\) were algebraic, then \(S\) would satisfy the nonzero algebraic
polynomial \(q(X)-q(S)\), a contradiction.  Hence

\[
 \boxed{q(\log2)\notin\overline{\mathbf Q}
 \quad\text{for every nonconstant }q.}               \tag{1.1}
\]

The cleared beta matrix \(Z_m(S)\) has entries affine in \(S\), and all
of its maximal minors have positive degree in the computed orders; its
principal Hankel determinant is nonconstant and nonzero.  Therefore an
identity

\[
 B=Z_m(\log2),qquad B\in M_m(\overline{\mathbf Q}) \tag{1.2}
\]

is impossible.  More generally, an algebraic block diagonalization

\[
 \det A=\det Z_m(\log2)\det D,qquad
 0\ne\det D\in\overline{\mathbf Q}                   \tag{1.3}
\]

is impossible.

## 2. Where the Weyl lift crossed the boundary

The formal identity

\[
 S[u^i]p(S+u)=[u^i](yp)(S+u)-[u^{i-1}]p(S+u)        \tag{2.1}
\]

is correct.  But its local chart is \(y=S+u\).  When \(S=\log2\), this
is a transcendental additive center.  Replacing scalar multiplication by
the Weyl operator does not make the center algebraic; it only rewrites
the same transcendental-centered jet identity.

The original interpolation determinants use algebraic centers and
truncated logarithms with algebraic coefficients.  Algebraic row and
column operations preserve that property.  Thus Note 2219 proves an
equivalence over \(\mathbf Q[S]\), but not a descent of that equivalence
to the number field.

The Bezout channel identity of Note 2220 and the marker separation of
Note 2222 are valid linear algebra after \(Z(S)\) is supplied.  They
cannot supply it, and complete separation would contradict (1.1).

## 3. Consequence for the Catalan route

The beta determinant can legitimately appear in either of two ways:

1. as a small period expression, as in an irrationality proof under an
   algebraicity/rationality assumption on that same period; or
2. inside an analytic estimate for an algebraic determinant, with the
   remaining terms coupled so that all transcendental center dependence
   cancels in the complete determinant.

It cannot be attached as an independent nonzero factor to an algebraic
interpolation determinant.  Therefore the active bridge must be:

> **Algebraicity-preserving Catalan insertion (APCI).** Derive the beta
> capacity gain as an upper bound for the original number-field
> interpolation determinant, or for a coupled sum of its minors, without
> isolating any nonconstant polynomial in a logarithmic period as an
> algebraic block.

APCI is an analytic row-test or coupled Cauchy--Binet problem.  Smith
saturation, marker separation, and packet packing remain potentially
useful after such a coupled identity is found, but none of them proves
APCI.

## 4. Effect on the claimed endgame

The following implications must be withdrawn:

* Note 2219 does not remove the algebraic realization gate;
* Note 2220 does not prove BPP;
* Note 2222 does not prove ASFC;
* Notes 2215--2216 already fail independently by Note 2221.

The currently proved components are the beta determinant's internal
all-place estimates and saturation, the formal jet identities, and the
reference determinant's uniform every-selection estimate.  Their
algebraicity-preserving coupling is still open.

## 5. Verification

Run

```text
python tools/check-note2223-algebraicity-no-go.py
```

The checker confirms nonconstant beta minors in representative orders
and verifies that all operations used in the no-go preserve the declared
coefficient field symbolically.

