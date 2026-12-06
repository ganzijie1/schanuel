# Two vertical Tate sheets prove uniform step-six rank

## Status

`THEOREM`: for every prime `Q>3` and fixed even `K>=4`, the two-vertical-
sheet step-six determinant is a nonzero modular section.  `COROLLARY`: it is
nonzero at the transcendental selected cofactor coordinate.  This does not
assert nonvanishing at every algebraic Legendre parameter.

## 1. The two vertical sheets

Write the Tate curve as

\[
 E_q=\mathbf G_m/q^{\mathbf Z}.
\]

Its nonzero two-torsion representatives are `-1`, `q^(1/2)`, and
`-q^(1/2)`.  Fix the two vertical sheets over

\[
 T_+=q^{1/2},\qquad T_-=-q^{1/2}.                                  \tag{1.1}
\]

For a prime `Q>3`, their nontrivial `[Q]`-preimages have representatives

\[
 u_{\epsilon,a,b}=\epsilon\zeta_Q^b q^{1/2+a/Q},
 \qquad \epsilon\in\{+-1\},                                      \tag{1.2}
\]

modulo `q^Z` and inversion, with the trivial preimage removed.  After
inversion, their valuations are

\[
 r_l=\frac{2l+1}{2Q},\quad 0\leq l\leq (Q-3)/2.                   \tag{1.3}
\]

Every layer below `1/2` contains `2Q` quotient nodes across the two sheets;
the terminal layer `r=1/2` contains `Q-1`.  Hence the total is

\[
 \frac{Q-1}{2}\,2Q+(Q-1)=Q^2-1=:n.                               \tag{1.4}
\]

This is exactly the two-sheet dimension in Note 483.

## 2. Why the top polynomial alternant is insufficient

For `u=cq^r`, the Tate coordinate satisfies

\[
 x(u,q)=cq^r+O(q^{\min(2r,1-r)})\quad(0<r<1/2),                   \tag{2.1}
\]

while at `r=1/2` its leading coefficient is `c+c^(-1)`.  Cubing the
leading coefficients is injective inside the nonterminal layers because
`gcd(3,2Q)=1`.  Nevertheless, the lower powers in the derivative
polynomials can have smaller `q`-valuation than their top `x`-powers.
Therefore the generalized polynomial alternant alone does not prove the
sparse determinant is nonzero.

## 3. Fourier--Cauchy--Binet expansion

After removing explicit nonzero row scalars, the even Eisenstein--Kronecker
coefficient has Tate expansion

\[
 \mathcal F_k(u,q)=
 \sum_{m\geq1}m^{k-1}\frac{u^m+q^m u^{-m}}{1-q^m}.                 \tag{3.1}
\]

Thus

\[
 \mathcal F_{K+6i}(u,q)
 =\sum_{m\geq1}(m^6)^i m^{K-1}\phi_m(u,q),
 \quad
 \phi_m=\frac{u^m+q^m u^{-m}}{1-q^m}.                             \tag{3.2}
\]

Cauchy--Binet expands the `n` by `n` determinant over frequency sets
`1<=m_1<...<m_n`.  Its row factor is

\[
 \left(\prod_s m_s^{K-1}\right)
 \Delta(m_1^6,\ldots,m_n^6),                                     \tag{3.3}
\]

which is nonzero in characteristic zero.

Sort the column valuations increasingly.  Rearrangement assigns the largest
frequencies to the smallest positive valuations.  For any other frequency
set `a_1<...<a_n`, one has `a_i>=i` for every `i` and strict inequality
somewhere.  Since all `r_j` are positive, its least possible weighted
valuation is strictly larger than that of

\[
 M_0=\{1,2,\ldots,n\}.                                             \tag{3.4}
\]

Hence `M_0` is the unique lowest frequency set.  It remains only to prove
that equal-valuation columns do not cancel within its leading coefficient.

## 4. The layer blocks are nonsingular

For a layer `r_l<1/2`, the leading coefficients across both sheets form
`mu_(2Q)`.  Rearrangement allocates a consecutive block of `2Q` frequencies.
Modulo `2Q` this is a complete residue system, so its phase matrix is a
discrete Fourier matrix and has nonzero determinant.

The terminal layer receives frequencies `1,...,Q-1`.  Its matrix is

\[
 C_{m,k}=2\cos(\pi km/Q),\qquad 1\leq m,k\leq Q-1.                 \tag{4.1}
\]

This matrix is nonsingular.  Indeed, writing
`2cos(m theta)=2T_m(cos theta)`, a linear combination of
`T_1,...,T_(Q-1)` vanishing at all roots of `U_(Q-1)` would be a scalar
multiple of `U_(Q-1)`.  But

\[
 U_{Q-1}=1+2\sum_{j=1}^{(Q-1)/2}T_{2j}                             \tag{4.2}
\]

has a nonzero `T_0` coefficient and is not in that span.  The scalar must be
zero.

Combining (3.3), the Fourier blocks, and (4.1), the coefficient of the unique
lowest Cauchy--Binet frequency set is nonzero.  Therefore

\[
 \det(\mathcal F_{K+6i}(u_j,q))_{0\leq i,j<n}\not\equiv0          \tag{4.3}
\]

for every prime `Q>3` and fixed even `K>=4` on these two sheets.

## 5. Consequences and limits

Equation (4.3) proves Target 2.1 of Note 484 for the vertical pair.  Its norm
is a nonzero algebraic section over the Legendre line, so all its zeros are
algebraic.  The generic selected circuit-cofactor coordinate is
transcendental; therefore the determinant is nonzero there for every member
of this countable prime-level family.

This implication does **not** prove that the determinant is nonzero at the
fixed algebraic test point `lambda=-1/2` for every `Q`.  Notes 480 and 483
give exact evidence only at `Q=3,5` for that point.

The horizontal sheet over `-1` is also excluded from this proof: it has
valuation-zero nodes, so different frequency sets can contribute at the same
lowest order.  Its determinant may still be nonzero, but requires a separate
root-of-unity/Eulerian block argument.

Finally, (4.3) proves rank, not a saturated finite-place gain.  Row
normalizations, torsion discriminants, and bad-level primes still require
the Hasse/Fitting audit of Notes 482--484, and the determinant remains split
from the logarithmic residual.

