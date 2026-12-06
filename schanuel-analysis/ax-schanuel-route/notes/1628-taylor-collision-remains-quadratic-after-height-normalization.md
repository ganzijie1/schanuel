# Note 1628. Taylor collision remains quadratic after height normalization

## 1. Proposed upgrade and conclusion

Retain the hypothetical relation

\[
 P(\lambda,\theta)=0,\qquad
 \theta=e^{\alpha\lambda},\qquad
 P(X,Y)\in K[X,Y]\text{ irreducible},                  \tag{1.1}
\]

and the exponential derivation

\[
 {\cal D}=\partial_X+\alpha Y\partial_Y.                \tag{1.2}
\]

Note 1622 gives the currently available one-variable transcendence-measure
cost, in the ordinary polynomial-height regime,

\[
 {\cal M}_{\theta,K}(D,H)
 \gtrsim_{\rm ledger}\frac{D^3H}{\log(D+2)}.            \tag{1.3}
\]

Here \(D\) is the degree of the final nonzero polynomial in \(\theta\), and
\(H\) is its logarithmic coefficient-height budget.  The notation in (1.3)
means the explicit expression which a sufficient small-value criterion must
beat after inserting the known measure.  It is not a lower bound for every
actual polynomial value.

Ordinary bivariate Hermite--Pade interpolation has only \(O(D^2)\) columns
and gives the optimistic gain \(O(D^2H)\).  Could the OpenAI pi preprint's
Taylor-collision determinant, with multiple near-anchor centers and separated
weights, amplify this beyond \(D^3H/\log D\)?

Under the standard degree-height ledger, it cannot.  Pairwise collision makes
the raw determinant saving quadratic in the matrix size, but determinant
height grows linearly in the same size.  Normalized by the height of the final
arithmetic object, the gain is again \(O(D^2H)\).  Exact contact with the
relation curve provides no exception: Note 1625 identifies it with
divisibility by \(P^T\).

This is a precise no-go for the present architecture, not a universal
impossibility theorem for every future auxiliary construction.

## 2. Column dimension and collision count

Let \(V_D\) be the effective bivariate column space used to construct the
final polynomial or resultant.  For the box
\(0\le i\le a\), \(0\le j\le b\),

\[
 N:=\dim V_D=(a+1)(b+1).                                \tag{2.1}
\]

If \(d_P=\deg_XP\) and \(e_P=\deg_YP\), the resultant degree has the
linear budget

\[
 D_R\le d_Pb+e_Pa.                                     \tag{2.2}
\]

Conversely, after absorbing the fixed degrees of \(P\) into constants,
balancing the two side lengths gives

\[
 N\le C_P(D_R+1)^2.                                    \tag{2.3}
\]

The exponent is unchanged for a separated weighted triangle.  The region
\(w_Xi+w_Yj\le L\) has \(O(L^2/(w_Xw_Y))\) lattice points, while its
coordinate extents are linear in \(L/w_X\) and \(L/w_Y\).  Weight separation
changes constants and shape, not the exponent two.

Choose an \(M\times M\) interpolation minor.  Then

\[
 M\le N\le C_P(D_R+1)^2.                               \tag{2.4}
\]

After translating to holomorphic test rows, partition the rows into Taylor
groups of sizes \(n_g\), with \(\sum_gn_g=M\).  Antisymmetry forces distinct
Taylor degrees inside each group.  The number of forced degree increments is

\[
 C_{\rm col}=\sum_g\binom{n_g}{2}\le\binom M2.          \tag{2.5}
\]

Equality requires one group.  More centers ordinarily split rows among more
groups and reduce the left side; they never make it exceed \(M^2/2\).

Let \(h\) be the arithmetic scale paid per matrix entry and \(\tau\) the
logarithmic analytic saving per forced Taylor degree.  Grant the favorable
ordinary balance

\[
 \tau\le C h.                                           \tag{2.6}
\]

This already grants that displacement \(e^{-\tau}\) can be bought at height
cost \(O(h)\).  The dependence relation (1.1) does not itself construct such
near-anchor centers.

The raw collision estimate is therefore

\[
 S_{\det}\le C\tau M^2.                                \tag{2.7}
\]

## 3. Keeping the full determinant

A determinant coefficient is a sum of products of \(M\) entries.  Its
standard logarithmic height budget is

\[
 H_{\det}\le C_1M\bigl(h+\log(M+1)\bigr).               \tag{3.1}
\]

Ignore the positive \(M\log M\) loss and grant
\(H_{\det}\asymp Mh\).  Combining (2.4), (2.6), and (2.7) gives

\[
 S_{\det}\le C_2M H_{\det}
             \le C_3D_R^2H_{\det}.                     \tag{3.2}
\]

This is deliberately favorable.  A literal determinant whose entries have
\(Y\)-degree \(D_R\) can have degree \(MD_R\).  Grant perfect structural
cancellation and charge it only degree \(D_R\).  Even then,

\[
 \frac{S_{\det}}
 {D_R^3H_{\det}/\log(D_R+2)}
 \le C_4\frac{\log(D_R+2)}{D_R}\longrightarrow0.        \tag{3.3}
\]

Charging the actual degree \(MD_R\) only worsens the cubic measure.

Before imposing (2.6), the exact break-even condition is

\[
 \frac{\tau}{h}>
 c\frac{D_R^3}{M\log(D_R+2)}.                           \tag{3.4}
\]

Since \(M\le C_PD_R^2\), a successful collision argument needs

\[
 \frac{\tau}{h}\gg\frac{D_R}{\log D_R}.                 \tag{3.5}
\]

Thus every unit of arithmetic height would have to buy a superconstant local
contraction.  The pi argument has an externally supplied approximation
exponent under its contradictory hypothesis.  Relation (1.1) supplies no
analogue.

## 4. Extracting one auxiliary polynomial

Alternatively, use the minor or its cofactors to select one auxiliary
polynomial.  There are two favorable extreme ledgers.  If coefficients can be
normalized back to entry height \(h\), a determinant/product pigeonhole
argument transfers only the average collision scale

\[
 S_Q^{\rm cert}\le\frac{S_{\det}}M\le C M\tau.          \tag{4.1}
\]

If instead one retains a cofactor and grants it the full determinant saving
\(O(M^2\tau)\), its standard height budget is \(H_Q=O(Mh)\).  Under
\(\tau=O(h)\), this again gives \(S_Q=O(MH_Q)\).  Thus in either favorable
extreme, equation (2.4) yields

\[
 S_Q^{\rm cert}=O(D_R^2H_Q).                            \tag{4.2}
\]

Any intermediate normalization interpolates between these two accounts.
Both ways of packaging the collision therefore have the same
height-normalized ceiling:

\[
 \boxed{S_{\rm collision}=O(D_R^2H_{\rm final}).}       \tag{4.3}
\]

The quadratic factor belongs either to determinant saving or determinant
height.  It cannot be counted in the first while omitted from the second.

## 5. Multiple centers and separated weights

Let \(K_0\) be the number of near-anchor centers.  Adding centers redistributes
the same \(M\le N\) rows among more packets, and

\[
 \sum_{j,g}\binom{n_{j,g}}2\le\binom M2.                \tag{5.1}
\]

Once all centers use one bivariate auxiliary space, neither \(K_0\) nor
separated weights increase \(N=O(D_R^2)\).

Genuinely new polynomial variables are not free.  To apply a one-variable
measure to \(\theta\), they must eventually be specialized or eliminated.
Specialization returns to the effective bivariate rank; elimination raises
the final degree and height.  A claimed \(D_R^{m+1}\) simplex gain which
continues to charge only bivariate degree \(D_R\) has omitted this cost.

There is also a prior arithmetic failure: (1.1) supplies one transcendental
anchor, not algebraic near-anchor centers with simultaneously controlled
height and displacement.  Note 1619 identified this missing packet.  The
present optimization grants such a packet for free and still finds no
degree-exponent surplus.

## 6. Relation-prime transversality

Exact Hermite rows at the anchor cannot be used as costless repetitions.
Note 1625 proves

\[
 P\mid Q,{\cal D}Q,\ldots,{\cal D}^{T-1}Q
 \quad\Longleftrightarrow\quad P^T\mid Q.               \tag{6.1}
\]

For a surviving relation curve, both relevant degree directions are
nonconstant.  Hence an auxiliary polynomial of degree scale \(D_R\) has at
most

\[
 T\le C_PD_R                                             \tag{6.2}
\]

consecutive exact contacts forced by the relation prime, not \(O(D_R^2)\).
If \(Q=P^TU\), its first nonzero residue is

\[
 {\cal D}^TQ
 \equiv T!({\cal D}P)^TU\pmod P.                        \tag{6.3}
\]

The exact zeros consume the degree of \(P^T\), and the first nonzero row
returns the transverse factor \(({\cal D}P)^T\); it creates no small factor.
Note 1626 further proves that the only curves on which this transversality is
an affine unit are coordinate lines, already excluded by
Lindemann--Weierstrass and Gel'fond--Schneider.

Thus exact contact cannot collapse Taylor groups for free.  Every useful
collision must come from approximate rows and obey the height-normalized
bound (4.3).

## 7. Optimization proposition

### Proposition 7.1

Assume:

1. the final arithmetic object has effective \(\theta\)-degree \(D\) and
   height budget \(H\);
2. its interpolation columns form a bivariate weighted polynomial region
   with \(N\le CD^2\);
3. an \(M\times M\) collision minor has \(M\le N\);
4. local Taylor contraction is at most a constant multiple of its arithmetic
   entry-height cost; and
5. determinants, cofactors, specializations, and eliminations are fully
   charged to final degree and height.

Then this architecture gives at most

\[
 S\le C'D^2H.                                           \tag{7.1}
\]

It cannot satisfy the known-measure target

\[
 S>C_{\theta,K}\frac{D^3H}{\log(D+2)}                  \tag{7.2}
\]

for all sufficiently large \(D\).

The proof is (2.3)--(4.3).  Relation-prime exact contact does not evade
hypothesis 4 because (6.1)--(6.3) supplies no small nonzero factor.

A successful refinement must prove at least one genuinely new input:

1. \(\tau/h\gg D/\log D\);
2. more than \(cD^2\) independent columns while final eliminated degree
   remains \(D\);
3. determinant-height compression by at least \(D/\log D\), without a
   compensating degree increase;
4. a special transcendence measure with degree exponent at most two; or
5. a structural resultant-degree collapse with matching height control.

Multiple centers, Ferrers unisolvence, separated weights, and Taylor
collision alone provide none of these.

## 8. Conclusion

The OpenAI pi collision mechanism amplifies an already available
approximation surplus.  At \((\lambda,\theta)\), algebraic dependence gives
exact zeros only through powers of the relation prime and gives no controlled
near-anchor approximation exponent.  Once determinant height is included,

\[
 O(D^2H)\quad\text{is available, whereas}\quad
 D^3H/\log D\quad\text{must be beaten}.                 \tag{8.1}
\]

The remaining deficit is \(D/\log D\).  Multiple centers and separated
weights alter constants, not this exponent.  Taylor collision therefore
does not repair Note 1622's cubic-measure gap.
