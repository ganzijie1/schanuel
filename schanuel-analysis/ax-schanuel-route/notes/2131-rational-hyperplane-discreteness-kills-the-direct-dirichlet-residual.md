# Note 2131. Rational-hyperplane discreteness kills the direct Dirichlet residual

## 1. The proposed small residual

Let

\[
 w=v_d(1,L)\in\mathbf R^N,qquad f\in\mathbf Q^N\setminus0,
 \qquad f\cdot w=0,                                         \tag{1.1}
\]

be the rational Veronese hyperplane of Note 2129.  Note 2130 proposed to
choose (m\in\mathbf Z^N), (q\ge1), with

\[
 \left\|w-{m\over q}\right\|_\infty
 \ll q^{-1-1/S},                                            \tag{1.2}
\]

and to use

\[
 \varepsilon=f\cdot{m\over q}                               \tag{1.3}
\]

as the small nonzero relation coordinate of an arithmetic interpolation
matrix.

## 2. The residual becomes exactly zero

Choose (A\ge1) with (Af\in\mathbf Z^N).  Since (f\cdot w=0),

\[
 |(Af)\cdot m|
 =q\left|(Af)\cdot\left({m\over q}-w\right)\right|
 \le A\|f\|_1q\left\|{m\over q}-w\right\|_\infty.           \tag{2.1}
\]

Under (1.2), the right side tends to zero like (q^{-1/S}).  But the
left side is a nonnegative integer.  Hence for every sufficiently good
approximant,

\[
 \boxed{(Af)\cdot m=0,qquad\varepsilon=0.}                  \tag{2.2}
\]

The approximating lattice points eventually lie in the same rational
hyperplane exactly.  Consequently all zero-grade ideal-block entries stay
zero, and any square minor using more return rows than quotient columns is
identically singular rather than small and nonzero.

Conversely, if (f\cdot m\ne0), then

\[
 \boxed{|f\cdot(m/q)|\ge {1\over Aq}.}                       \tag{2.3}
\]

Thus a deliberately nonzero residual has only the exponent (q^{-1}),
exactly matching common-denominator clearing.  The fractional Dirichlet
surplus (1/S) disappears.

## 3. Consequence for the LVLI design

The block-order lemma and Hilbert-density inequality of Note 2130 remain
valid.  What fails is their proposed source of a *nonzero* small block.
No direct rational approximation of the exact rational relation coordinate
can instantiate it.

The small block must instead come from a quantity whose annihilating normal
is not a fixed rational lattice vector.  Two concrete candidates remain.

1. **Tangent defect.**  At a smooth least-degree relation, the gradient
   \(\nabla P(L)\) consists of lower-degree logarithmic polynomial values.
   Rational approximations to tangent directions can give genuinely small
   nonzero values of \(\nabla P(L)\cdot v\), because this normal is not a
   rational vector unless arity/degree descent has already occurred.

2. **Veronese defect.**  Approximate (v_d(1,L)) by rational points in the
   rational hyperplane (f^\perp), but do not force them to lie on the
   Veronese variety.  The rational hyperplane condition is exact; the small
   quantities are then the quadratic Veronese equations.  Their normals
   vary with the point and are not the fixed relation vector (f).

Both candidates require a multilevel jet determinant.  Ordinary value rows
alone are now rigorously excluded.

## 4. Relation to the geometric obstruction

Equation (2.2) is the arithmetic form of the zero-weak-loss descent in
Note 2119.  Preserving the exact rational relation at all places keeps the
incidence inside the same height-one hyperplane and makes the determinant
singular.  Leaving that hyperplane restores nonvanishing but pays exactly
one denominator unit.  A useful construction must move in a transverse
normal that itself varies--precisely the role sought earlier from multilevel
theta lifting or higher tangent data.

Run: `python tools/check-note2131-rational-hyperplane-discreteness.py`

