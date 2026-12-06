# Note 2122. Nesterenko multiplicity closes the adaptive-jet nonvanishing gate

## 1. The fixed consecutive jet is not universal

For the logarithmic G-functions of Note 2121, consider the tensor monomials

\[
 M_\nu(z)=\prod_iL_i(z)^{\nu_i},\qquad |\nu|\le d,
 \qquad N=\binom{n+d}{d}.                            \tag{1.1}
\]

The most naive interpolation determinant uses coefficients
\([z^k]M_\nu\) for \(0\le k<N\).  Exact factorization already shows that
this determinant can vanish without a multiplicative relation among the
\(\beta_i\).

For \(n=2,d=2\), writing \(c_i=\beta_i-1\), it is

\[
 -{c_1^4c_2^4(c_1-c_2)^4
 (c_1-2c_2)(c_1+c_2)(2c_1-c_2)\over4320}.           \tag{1.2}
\]

The extra resonance factors are not excluded by multiplicative
independence of \(1+c_1,1+c_2\).  At \(d=3\) a further irreducible
degree-twelve factor appears.  Thus a fixed consecutive Wronskian is not
the correct all-parameter object.

## 2. An exact repaired Ferrers minor

Take

\[
 (c_1,c_2)=(2,1),\qquad d=2.                         \tag{2.1}
\]

The consecutive rows \(0,1,2,3,4,5\) have rank five, exactly as the factor
\(c_1-2c_2\) predicts.  The adaptive derivative set

\[
\boxed{K=\{0,1,2,3,4,6\}}                            \tag{2.2}
\]

has

\[
\boxed{\det\bigl([z^k]M_\nu\bigr)_{k\in K,|\nu|\le2}
 ={1\over90}\ne0.}                                  \tag{2.3}
\]

So the first resonance is repaired by one Ferrers gap; no change of the
function packet is needed.

## 3. Polynomial vector field

Put

\[
 A(z)=\prod_{j=1}^n(1+c_jz).                         \tag{3.1}
\]

The curve

\[
 \gamma(z)=(z,L_1(z),\ldots,L_n(z))                 \tag{3.2}
\]

is a trajectory, up to reparametrization, of the polynomial vector field

\[
 \xi=A(z)\partial_z+
 \sum_{i=1}^n {c_iA(z)\over1+c_i z}\partial_{X_i}.   \tag{3.3}
\]

At \(\gamma(0)=(0,0,\ldots,0)\), \(A(0)=1\), so the vector field is
nonsingular.

By Note 2121 the trajectory is Zariski dense.  If a proper
\(\xi\)-invariant irreducible germ passed through \(\gamma(0)\), uniqueness
of the nonsingular integral curve would put the entire local trajectory in
that germ.  Its algebraic continuation would then contain the Zariski
closure of \(\gamma\), namely the whole space.  This is impossible.
Therefore the local D-property holds at the origin.

## 4. Uniform adaptive-jet existence

Nesterenko's local multiplicity theorem for polynomial vector fields with
the D-property now applies.  In the degree convention separating the base
coordinate from the \(n\) function coordinates, it gives a constant
\(C_\beta\), depending on the fixed vector field, such that every nonzero
polynomial \(P(X_1,\ldots,X_n)\) of degree at most \(d\) satisfies

\[
\boxed{
 \operatorname{ord}_{z=0}P(L_1(z),\ldots,L_n(z))
 \le C_\beta d^n.}                                  \tag{4.1}
\]

Consequently the coefficient map

\[
 P\longmapsto
 \bigl([z^k]P(L(z))\bigr)_{0\le k\le C_\beta d^n}    \tag{4.2}
\]

is injective.  Linear algebra then supplies an \(N\)-element derivative
set

\[
 K_d\subset\{0,\ldots,\lfloor C_\beta d^n\rfloor\}   \tag{4.3}
\]

for which

\[
 \det\bigl([z^k]M_\nu\bigr)_{k\in K_d,|\nu|\le d}
 \ne0.                                               \tag{4.4}
\]

This proves the all-degree existence of an adaptive Ferrers/Hermite minor.
It does not identify a universal row shape and the theorem's constant is
not yet optimized for the arithmetic ledger.

The 2026 global refinement of Binyamini--Salant replaces local degree
control by height-sensitive global order and lower-bound statements under
an arithmetic D-property.  Its new estimates are directly relevant to
choosing \(K_d\), but they do not by themselves prohibit one exact zero at
\(z=1\).

## 5. What is closed and what remains

The LGSL program now has the following status.

| gate | status |
|---|---|
| functional algebraic independence | proved by monodromy |
| fixed consecutive jet determinant | false uniformly |
| existence of an adaptive jet minor | proved via the D-property |
| order bound of optimal scale \(O(d^n)\) | supplied up to a field-dependent constant |
| arithmetic denominator/height control of a chosen minor | open |
| lifting an exact zero at \(z=1\) to a functional zero | open |

The remaining obstruction is arithmetic, not nonvanishing.  A
multiplicity estimate controls high contact at \(z=0\); it does not turn
the single relation \(F(L(1))=0\) into high contact.  The next construction
must combine interpolation at \(z=0\) with the exact specialization zero at
\(z=1\), then beat the collective denominator and height cost.

## 6. Sources

- G. Binyamini and Y. Salant, *Sharp zero estimates for trajectories of
  polynomial vector fields*, arXiv:2609.24148.
- Nesterenko's local D-property theorem, quoted there as Theorem 3 from
  *Introduction to Algebraic Independence Theory*, Chapter 3, Theorem 2.3.

Run: python tools/check-note2122-logarithmic-adaptive-jets.py
