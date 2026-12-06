# The leading Pluecker coordinate avoids cyclic closure

## 1. Triangular translation on Laurent monomials

Order the Laurent monomials `x^a y^b` so that, for each fixed torus weight
`b`, lowering any additive exponent moves strictly downward.  Translation
acts by

\[
 \rho(z,u)(x^a y^b)
 =u^b(x+z)^a y^b
 =u^b x^a y^b+\text{lower additive monomials of weight }b. \tag{1.1}
\]

Hence its matrix in the ordered monomial basis is triangular, with diagonal
entry `u^b` on `x^a y^b`.  This statement uses the original finite
monomial space; no translation-cyclic completion is required.

## 2. The leading Pluecker coordinate

Let `S subset K[G]` be an `N`-dimensional finite Laurent-polynomial space.
Choose a row-echelon basis `P_1,...,P_N` for the order above, with distinct
leading pivot monomials

\[
                         m_j=x^{a_j}y^{b_j}.               \tag{2.1}
\]

Normalize the leading coefficient matrix to the identity over `K`.  Let
`lambda_top` be the coordinate covector on `wedge^N K[G]` selecting
`m_1 wedge ... wedge m_N`.  Triangularity gives the exact identity

\[
 \boxed{
 \left\langle\lambda_{top},
   \bigwedge_{j=1}^N\rho(z,u)P_j\right\rangle
       =u^{B_S},\qquad B_S=\sum_{j=1}^N b_j.}              \tag{2.2}
\]

All lower translation descendants disappear from this coefficient.  In
the language of Note 1394, `lambda_top` annihilates the additive
orbit-displacement span; its only remaining matrix coefficient is the
explicit determinant character `u^(B_S)`.

Twisting the determinant line by the inverse character `y^(-B_S)` yields

\[
 y^{-B_S}
 \left\langle\lambda_{top},
   \bigwedge_j\rho(z,u)P_j\right\rangle=1.                 \tag{2.3}
\]

Thus every finite source space has a nonzero constant balanced leading
Pluecker coordinate without paying the cyclic-closure dimension of Note
1396.

## 3. Integral form and height

For an `O_K`-lattice `Lambda subset S`, do not divide arbitrarily by pivot
coefficients.  Take the primitive exterior lattice
`wedge^N Lambda` and its first nonzero monomial coordinate.  After one
explicit denominator clearing, (2.2) becomes

\[
                         c_S u^{B_S},\qquad c_S\in O_K\setminus\{0\}. \tag{3.1}
\]

The finite-place cost is the primitive Pluecker height/content of the
source lattice.  Crucially, no derivative factorial has entered yet.  This
is a genuine improvement over forming the full leaf Wronskian first.

It is not a claim that `c_S` is a unit or has small height.  Proving that
for the cofactor/Ferrers lattice is an arithmetic SAGBI/primitive-minor
problem.  But (3.1) isolates that problem from the much larger ambient
cyclic module.

## 4. Two exact examples

For the additive space

\[
                         S=\langle x^2+x,\ x+1\rangle,     \tag{4.1}
\]

the pivots are `x^2,x`.  After `x -> x+z`, their two-by-two leading
coefficient determinant is identically one, although lower coefficients
depend on `z`.

For

\[
 S=\langle x^2y+2xy+3,\ xy^2+y\rangle,                    \tag{4.2}
\]

the pivots are `x^2y,xy^2`; translation gives leading determinant `u^3`.
Multiplication by the inverse total character `u^(-3)` gives one.

## 5. The remaining analytic comparison

The covector `lambda_top` extracts ambient Laurent coefficients.  Philippon
requires small values at the numerical exponential point, while the
Schwarz estimate of Note 1390 is expressed through leaf jets.  To use
(3.1), one must construct a **bordered observability map**

\[
 \text{leaf jets/remainders}
 \longrightarrow
 \text{the leading Pluecker line}                         \tag{5.1}
\]

whose primitive determinant and denominators are much smaller than the
full confluent factorial `Phi_(n,T)`.  The existing Ferrers/Hermite
programme is precisely suited to (5.1): triangular top pivots can eliminate
most descendants before the divided-derivative lattice is formed.

This is now the sharp primitive target:

1. use the original `N_D=Theta(D^(n+1))` normal-monomial source, not its
   possible `D^(2n)` cyclic closure;
2. exhibit its primitive leading pivot `c_D` with controlled height;
3. identify the adjacent omitted leaf coefficient as a nonzero analytic
   remainder;
4. prove that the bordered transition from that remainder to (3.1) avoids
   the full factorial cost and supplies the strict Philippon surplus.

Equation (2.2) closes the algebraic noncancellation part of this target.
The nonzero small remainder and its quantitative transition remain open.

## 6. Verification

`tools/check-leading-pluecker-translation.py` verifies (4.1)--(4.2), the
triangular leading minors, and the inverse-character balance exactly.
