# The exponentiated log product is a flat phase, not an arithmetic divisor

## Status

`THEOREM` for the branch law, flatness, product-formula neutrality, and
zero canonical interaction height of the two zero-dimensional Kummer
classes.  `BARRIER` for the line-valued escape left open in Note 465 and
for an independent Kronecker-theta repair.

## 1. Algebraic automorphy but no contraction

Put `tau=2 pi i`, choose logarithms `L_2,L_3`, and define

\[
 s=\exp\left(\frac{L_2L_3}{\tau}\right).
\]

Under independent branch changes,

\[
 L_2\mapsto L_2+m\tau,
 \qquad L_3\mapsto L_3+n\tau,
\]

one has

\[
 s\mapsto
 s\exp(mL_3+nL_2+mn\tau)=3^m2^n s.
\]

Thus the transition multiplier is algebraic.  But on the principal real
branches,

\[
 \frac{L_2L_3}{2\pi i}=-\frac{iL_2L_3}{2\pi},
 \qquad |s|=1.
\]

The logarithm product survives only as phase.  Removing the factor `i`
would put the product in the modulus, but the branch multipliers would
become nonalgebraic unit phases.  Algebraic monodromy and archimedean
contraction cannot be obtained simultaneously by this exponential.

## 2. It is the symmetric flat gauge

On the universal cover,

\[
 d\log s
 =\frac{L_3dL_2+L_2dL_3}{\tau}
 =d\left(\frac{L_2L_3}{\tau}\right),
\]

so its curvature is zero.  By contrast a Poincare connection has local
potential

\[
 A_{12}=\frac{L_2dL_3}{\tau},
 \qquad
 F_{12}=\frac{dL_2\wedge dL_3}{\tau}.
\]

The transposed potential has opposite curvature.  Their symmetric sum is
exactly `d log s`, and the curvatures cancel.  This is the geometric form
of the symmetry mismatch in Notes 451 and 461: the nontrivial Poincare
class is alternating, while the symmetric logarithm product is a flat
gauge potential.

The factor of automorphy is itself the coboundary of the nowhere-zero
analytic function `s`.  It therefore gives a holomorphically trivial flat
line, not a new Chern class or determinant degree.

## 3. Complete finite-place ledger

The branch multiplier `g=2^n3^m` satisfies

\[
 \log|g|_\infty=n\log2+m\log3,
\]

\[
 \log|g|_2=-n\log2,
 \qquad
 \log|g|_3=-m\log3,
\]

and is a unit at every other place.  The sum is zero.  Over
`Z[1/6]`, `g` is already a unit, so the cone

\[
 [\mathcal O\mathop{\longrightarrow}^{g}\mathcal O]
\]

is contractible and has no Fitting divisor.  Over `Z`, its vertical
divisor is principal, branch-dependent, and exactly compensated at
infinity.  It contains the separate valuations of `2` and `3`, not their
logarithm product.

Multiplying theta/moment columns by powers of `s` only produces diagonal
column rescalings.  Every maximal minor acquires a principal factor
`2^N3^M`; source saturation and the product formula remove it.  Since
`|s|=1`, the absolute checkerboard/Pluecker estimate cannot see it either.

## 4. What Kronecker theta adds

The Kronecker theta section on an elliptic Poincare bundle has the same
bilinear automorphy factor, but its nontrivial information lies in its
theta ratio, diagonal divisor, and alternating mixed curvature.  Removing
that part leaves the flat exponential above.  Keeping it introduces an
elliptic modulus, polarization, q-product, and a new divisor which is not
triggered by the relation `log(2)log(3) in Q`.

After restriction to the Kummer translations, symmetricizing to retain
`L_2L_3` cancels the two Poincare curvatures.  An independent Jacobi theta
carrier is therefore again product-formula neutral as in Note 428 unless
the target point lies on a canonical algebraic theta divisor.  The points
`log2,log3` have no such torsion condition.

## 5. Direct height and symbol checks

The algebraic Poincare/Kummer line can be descended, but its exponential
coordinate on the universal cover is not thereby an algebraic section.
At the fixed point `(2,3)` the pulled-back line over `Q` is abstractly
trivial; no known algebraic trivialization has coordinate `s(2,3)`.

The Contou--Carrere symbol of two constants is trivial:

\[
 (2,3)_{\rm CC}=2^{v(3)}=1.
\]

Likewise constant units give no Deligne-pairing intersection divisor.
Most decisively, the explicit mixed-Hodge computation of the interaction
height of two zero-dimensional Kummer classes gives

\[
 \operatorname{ht}(B)
 =\frac1{2(2\pi i)^2}
   \operatorname{Im}(\log|a|\log|b|)=0.
\]

Thus the individual real-splitting invariants may contain `log|a|` and
`log|b|`, while their canonical biextension interaction height is zero.

`FLAT-PHASE NO-GO.`  The candidate `s` has all three relevant invariants
equal to zero: no algebraic/relative-Fitting divisor, no curvature or
degree, and no principal-branch Hermitian log norm.  The standard
Kronecker/Jacobi completion restores nontrivial geometry only through an
unrelated alternating divisor.  Any successful line-valued construction
must therefore introduce a genuine higher-dimensional intersection,
nontrivial degeneration, or algebraic target divisor coupled to the
circuit; exponentiating the bare logarithm product is insufficient.

