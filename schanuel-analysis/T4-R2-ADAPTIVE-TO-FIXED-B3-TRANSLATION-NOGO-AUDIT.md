# T4-R2 adaptive-to-fixed B3 translation audit

## Scope and verdict

This audit tests the proposed repair of the adaptive quotient exterior:
given six quotient-independent Roy-small columns, can one choose a node of
the actual rank-two Roy grid at which the prescribed packet

\[
 B_3=\{(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)\}
\]

has rank six?

The universal statement is false, even after imposing all three properties
which matter here: integral coefficient columns, a nonzero integral adaptive
quotient owner, and uniform polydisc smallness.  There is a common-factor
construction for which the B3 determinant is identically zero as a function
of the node, rather than merely zero at many grid points.

This does not rule out selecting a different transverse six-space from the
entire large Taylor fibre.  It rules out the step

```text
arbitrary adaptive quotient six-space
    + translation over the Roy grid
    => one fixed-B3-full-rank node.
```

The larger existential restricted-invertibility problem remains open.

```text
ADAPTIVE_SIX_TO_SOME_TRANSLATED_B3_NODE: FALSE
STRUCTURED_TRANSLATION_FAMILY_CAN_ANNIHILATE_ALL_NODES: TRUE
COUNTERSPACE_INTEGRAL_QUOTIENT_OWNER: NONZERO_INTEGER
COUNTERSPACE_POLYDISC_HALO_PRESERVED: TRUE
GRID_ZERO_COUNT_FOR_NONIDENTICAL_DETERMINANT: INSUFFICIENT_BY_EXPONENT
NODE_SELECTION_PRESERVES_UNIFORM_HALO: TRUE
NODE_SELECTION_GIVES_SAME_ARITHMETIC_OWNER: FALSE
LARGE_FIBRE_EXISTENTIAL_B3_TRANSVERSALITY: OPEN
MULTIVARIATE_ROY_HALO_PROVIDER: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Actual differential model

Use the coefficient lattice

\[
 \Lambda_{A,B}=\mathbf Z[X_1,X_2,Y_1,Y_2]_{
  0\le a_i\le A,\ 0\le b_i\le B}
\]

and the commuting Roy derivations

\[
 D_i=\partial_{X_i}+Y_i\partial_{Y_i}.
\]

Along the exponential trajectory

\[
 (X_i,Y_i)=(z_i,e^{z_i}),
\]

these are exactly `partial/partial z_i`.  Thus the following calculation is
simultaneously a coefficient-lattice calculation and the actual analytic
translation calculation.

Fix one quotient node `c` and write

\[
 Q_c=\Lambda_{A,B}/(Y_1-c)^3.
\]

The monic division basis in `Y_1-c` makes `Q_c` an integral free module; no
denominator is introduced.

## 2. Common-factor six-space

Run the quotient-balanced Taylor construction in the slightly smaller box
with first `X` degree at most `A-5`.  Subtracting five from `A` changes none
of the exponents.  Its positive quotient dimension supplies an integral
polynomial `H` satisfying

\[
 \bar H\ne0\quad\hbox{in }Q_c
\]

and the sampled Taylor smallness.  Whenever the proven polydisc version of
the Taylor lemma is used, `H` is uniformly small on the inner bidisc.  Define

\[
 V_j=X_1^jH,\qquad 0\le j\le5.                 \tag{2.1}
\]

All six columns lie in the original degree box.  They are quotient
independent: if

\[
 \sum_{j=0}^5a_jX_1^j\bar H=0,
\]

then multiplication by the nonzero polynomial `sum a_j X_1^j`, whose leading
coefficient is a nonzero rational unit, is injective in the polynomial ring
`Q_c[X_1]`; hence every `a_j` is zero.

There is also a literal integer owner.  In the adapted quotient expansion of
`H`, choose one fixed `(X_2,Y_1-c,Y_2)` slice and let `r` be the least `X_1`
degree with nonzero coefficient `h_r`.  In the six columns (2.1), select the
six coefficient rows of degrees `r,...,r+5` in that slice.  The resulting
Toeplitz matrix is lower triangular with diagonal `h_r`, so

\[
 \det U=h_r^6\in\mathbf Z\setminus\{0\},
 \qquad |\det U|\ge1.                         \tag{2.2}
\]

If the adapted coefficient radius is `X=exp(N^(d+o(1)))`, then

\[
 \log|\det U|\le6\log X=N^{d+o(1)},
 \qquad d=1<u={17\over15}.                    \tag{2.3}
\]

Returning to the monomial basis adds only the already charged
`O(K)=N^(k+o(1))`, with `k=8/15<d`.

## 3. The translated B3 determinant is identically zero

Put `h(z_1,z_2)=H(z_1,z_2,e^{z_1},e^{z_2})` and
`g_j(z_1)=z_1^j`.  Then the analytic realization of (2.1) is

\[
 f_j=h g_j.
\]

At every point, the six B3 row vectors across `j=0,...,5` are

\[
\begin{aligned}
 f                 &=hG_0,\\
 \partial_1f       &=h_1G_0+hG_1,\\
 \partial_2f       &=h_2G_0,\\
 \partial_1^2f     &=h_{11}G_0+2h_1G_1+hG_2,\\
 \partial_1\partial_2f&=h_{12}G_0+h_2G_1,\\
 \partial_2^2f     &=h_{22}G_0,
\end{aligned}                                      \tag{3.1}
\]

where

\[
 G_i=(g_0^{(i)},\ldots,g_5^{(i)}).
\]

All six rows lie in `span{G_0,G_1,G_2}`.  Therefore

\[
 \operatorname{rank}\big((D^\beta V_j)(z)\big)_{
       \beta\in B_3,\ 0\le j\le5}\le3             \tag{3.2}
\]

for every complex node `z`, and

\[
 \det\big((D^\beta V_j)(z)\big)\equiv0.            \tag{3.3}
\]

This annihilates the whole structured translation family, including every
point of the `K^2` Roy grid.  No polynomial or exponential-polynomial zero
count can revive a determinant which is identically zero.

## 4. Halo preservation

The counterspace can be made from the actual Taylor-small output, not only
from abstract coefficient vectors.  If

\[
 \|h\|_{D_R^2}\le e^{-V},
\]

then for `0<=j<=5`

\[
 \|z_1^jh\|_{D_R^2}\le\max(1,R^5)e^{-V}.            \tag{4.1}
\]

The active bidisc radius is polynomial in `N`, so the loss in (4.1) is
`O(log N)=o(N^u)`.  Cauchy on a slightly smaller bidisc, or the fixed-degree
Leibniz formula, gives the same conclusion for every required grid jet.  For
growing jet order `H_order`, multiplication by a degree-five polynomial costs
only `O(log H_order+log R)` in logarithmic scale.  Thus the six columns retain
the `exp(-N^(u+o(1)))` halo whenever `H` has it.

This point is important: failure of B3 rank is not purchased by losing
analytic smallness.  It is a tensor-position failure of the six columns.

## 5. Why a nonzero-determinant zero count is also too weak

For six arbitrary columns of coordinatewise degrees `(A,A,B,B)`, each entry
of the B3 matrix has the same degree bounds because `D_i` preserves them.
Its determinant `F` therefore satisfies

\[
 \deg_{X_i}F\le6A,\qquad \deg_{Y_i}F\le6B.           \tag{5.1}
\]

On a one-axis Roy progression

\[
 X=\alpha+m\lambda,\qquad Y=cq^m,
\]

the restriction is an exponential polynomial

\[
 \sum_{s=0}^{6B}q^{sm}P_s(m),\qquad \deg P_s\le6A.  \tag{5.2}
\]

It obeys a constant-coefficient recurrence of order at most

\[
 R_{\rm rec}=(6B+1)(6A+1)=N^{a+b+o(1)}.              \tag{5.3}
\]

A consecutive grid of length at least this order would detect a nonzero
sequence.  The present optimized tuple has

\[
 k={8\over15}<a+b={22\over15}.                       \tag{5.4}
\]

Thus `K=N^(k+o(1))` is far shorter than the elementary recurrence threshold.
Using both axes squares both counts and does not improve the exponent
comparison.  Moreover, (3.3) shows that even an arbitrarily long grid cannot
handle all adaptive six-spaces.

Any sharper nonvanishing theorem would have to use special information about
how the six columns sit inside the *whole* Taylor fibre, rather than merely
their degree and independence.

## 6. Same-owner and node-selection ledger

Uniform polydisc smallness means that choosing a node after constructing the
columns has no halo cost.  This is the one favorable part of the proposal.

The arithmetic owner (2.2), however, belongs to an adaptive coefficient
minor.  If some unrelated six-space had a nonzero B3 determinant at a node,
that determinant would still be a generally transcendental complex number
of size at most `exp(-6N^(u+o(1)))`.  Node selection does not identify it with
`h_r^6`, and interpolation back to the coefficient owner has the previously
proved critical inverse cost.  Therefore a successful nonzero node would
still require an adelic or chain-level same-owner identity.

For the explicit common-factor space, the mismatch is absolute:

\[
 h_r^6\ne0\quad\hbox{but}\quad
 \det B_3(V_0,\ldots,V_5;z)=0\quad\hbox{for all }z.   \tag{6.1}
\]

## 7. Exact remaining target

What remains logically possible is a theorem using the full near-dimensional
collision direction space `W_N`, not a previously chosen adaptive six-space:

\[
 \exists z\in\mathcal G_N:\quad
 \operatorname{rank}(B_3(z)|_{W_N})=6.               \tag{7.1}
\]

It must also attach the winning B3 determinant to the same arithmetic owner.
Neither (7.1) nor that attachment follows from quotient entropy, translation,
or the elementary zero count above.

## Reproduction

Run

```powershell
python computations/check_t4_r2_adaptive_to_fixed_b3_translation_nogo.py
```

The checker verifies the exact row factorization (3.1), symbolic determinant
zero, an integral quotient-independent example with unit Toeplitz owner, the
degree/recurrence exponents, and the theorem/open contract.

