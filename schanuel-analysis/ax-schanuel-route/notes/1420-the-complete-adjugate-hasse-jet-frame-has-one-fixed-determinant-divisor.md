# The complete adjugate Hasse-jet frame has one fixed determinant divisor

## 1. The moving-minor problem can be removed for the spatial frame

Note 1409 constructs, on a clean Jacobian chart, adjugate leaf coordinates

\[
 G_j(Q,X)=\sum_i \operatorname{adj}(A(Q))_{ji}f_i(X),
 \qquad \Delta(Q)=\det A(Q),                              \tag{1.1}
\]

whose restrictions to the exponential leaf through `Q` satisfy

\[
 G_j(Q,\Gamma_Q(z))=\Delta(Q)z_j+O(|z|^2).               \tag{1.2}
\]

The degree-one and degree-two symbols were checked there.  The full
truncated Hasse-jet matrix has a stronger exact property: all its moving
dependence in the determinant is a power of the one fixed function
`Delta(Q)`.

For `T>=1`, put

\[
 \mathcal A_T=\{\alpha\in\mathbb N^n:|\alpha|<T\}
\]

and form the square coefficient matrix

\[
 C_T(Q)=\left([z^\beta]\prod_{j=1}^n
 G_j(Q,\Gamma_Q(z))^{\alpha_j}\right)_{
 \beta,\alpha\in\mathcal A_T}.                           \tag{1.3}
\]

Rows and columns are ordered by total degree, followed by any common order
inside each shell.

## 2. Exact determinant theorem

Because every `G_j` has order one, the entry in row `beta`, column `alpha`
is zero when `|beta|<|alpha|`.  When the two total degrees equal `d`, only
the linear terms in (1.2) can contribute.  Hence the whole degree-`d`
diagonal block is

\[
                         \Delta(Q)^d I_{\binom{d+n-1}{n-1}}.           \tag{2.1}
\]

Therefore

\[
 \boxed{\det C_T(Q)=\Delta(Q)^{E_{n,T}}},\qquad
 E_{n,T}=\sum_{d=0}^{T-1}d\binom{d+n-1}{n-1}
        =n\binom{T+n-1}{n+1}.                           \tag{2.2}
\]

No factorial occurs.  Matrix (1.3) uses coefficient extraction, equivalently
Hasse jets.  Ordinary derivatives would put `beta!` in every row and would
reintroduce the artificial factorial determinant that caused the earlier
ledger loss.

The higher coefficients of `exp(z)` may themselves contain factorial
denominators.  They occur only strictly below the total-degree block
diagonal and do not enter (2.2).  Thus the determinant formula is exact
even though individual off-diagonal entries need not be integral.

## 3. Consequence at the minimal-counterexample point

On the selected clean chart, `Delta(q) != 0`.  It is one fixed complex
number, independent of `T`.  Consequently

\[
 \log|\det C_T(q)|=E_{n,T}\log|\Delta(q)|.               \tag{3.1}
\]

This is qualitatively different from an arbitrary sequence of rational
functions `R_T(q)`.  Such a sequence can be superexponentially small at a
transcendental point with no height lower bound.  The fixed-base power in
(3.1) has a completely known asymptotic cost `O(E_{n,T})`; no arithmetic
lower bound for a new moving minor is required at each order.

The inverse spatial transition also has a controlled determinant divisor:
after localizing once at `Delta`, it is an isomorphism over
`K[V][1/Delta]`, and its determinant denominator is exactly
`Delta^{E_{n,T}}`.  This turns the vague requirement of a bounded moving
trivialization into one explicit divisor.

## 4. What this closes and what remains

This result closes the **spatial-frame part** of parameter-jet completion:

* every spatial jet below order `T` is represented;
* the complete frame is nonzero at `q`;
* its determinant has no unexplained Pluecker coordinate;
* Hasse normalization removes factorial diagonal loss;
* all dependence on `q` is the power of one fixed chart minor.

It does not yet arithmetize the auxiliary remainder itself.  If the map from
the rational auxiliary lattice into this spatial frame has determinant
`B_T(Q)`, then

\[
                 \det(\text{actual jet packet})
                    =\Delta(Q)^{E_{n,T}}B_T(Q).          \tag{4.1}
\]

The new theorem removes the first factor from the arithmetic problem.  The
remaining target is now precise:

\[
 \boxed{B_T(Q)\text{ must be a fixed-field algebraic determinant, or have
 a fixed-divisor factorization analogous to (2.2).}}                  \tag{4.2}
\]

Notes 1402 and 1407 show that an arbitrary kernel Pluecker coordinate does
not have this property.  The auxiliary packet must therefore be expressed
through the adjugate monomial frame before exteriorization, rather than by
selecting an uncontrolled kernel minor afterward.

## 5. Verification

`tools/check-complete-adjugate-hasse-frame.py` constructs generic formal
maps with prescribed linear part `Delta I`, verifies the exact determinants
in dimensions one through three, checks the shell exponent identity, and
confirms that arbitrary higher and factorial-denominator terms do not alter
the determinant.

