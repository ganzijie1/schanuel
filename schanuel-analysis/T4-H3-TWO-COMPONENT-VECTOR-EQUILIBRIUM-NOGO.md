# Two-component vector equilibrium and exterior capacity

Date: 2026-11-28

## 0. Verdict

Allowing the two dual polynomials to have different root densities does
not evade the minimal two-anchor obstruction.

At fixed exterior rank two, the leading determinant rate is a tropical
assignment maximum.  If

\[
 V_i(x)=\int\log|x-t|\,d\nu_i(t),
\]

then the anchor rate, before conditioning loss, is

\[
 \max\{V_1(a_0)+V_2(a_1),\ V_1(a_1)+V_2(a_0)\}.      \tag{0.1}
\]

There is no Nikishin mutual-energy term
`-I(nu_1,nu_2)` in (0.1).  The same assignment law holds at the sampled
markers.  Thus different densities can redistribute scalar potential
between the two rows, but exteriorization alone creates no negative
interaction capable of cancelling the coefficient-height obstruction.

More decisively, the dual exterior capacity is a supremum over all legal
pairs.  The common-density pair `P,xP` from the preceding audit remains
legal and has positive rate `2G`; after conversion from minors to entry
height it gives rate `G`.  A distinct-density pair of zero rate would only
be a weak dual certificate, not a construction of a small primal
Hermite--Pade matrix.

For the full square, the rigorous conclusion therefore remains

\[
                 \log H\geq {1\over10}s^2-O(s\log s). \tag{0.2}
\]

for every primitive two-anchor matrix relation in the model below,
independently of which vector-equilibrium ansatz is used to search for it.

```text
DISTINCT_ROOT_DENSITIES_ALLOWED:                     YES
RANK_TWO_TROPICAL_ASSIGNMENT_FORMULA:                PROVED
FREE_NIKISHIN_NEGATIVE_INTERACTION:                  ABSENT
ANCHOR_EXPONENTIAL_CONDITIONING_LOSS:                EXPLICIT
UNIVERSAL_TWO_ANCHOR_NO_GO:                          PROVED
ZERO_RATE_DUAL_PAIR_IMPLIES_SMALL_PRIMAL_MATRIX:     FALSE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Algebraic two-anchor model

Let `A_s` be the two anchor columns and `B_s` the `M` sampled Hermite
columns.  A primitive matrix relation has the form

\[
                         A_sY+B_sX=0,                \tag{1.1}
\]

where `Y` is `2 by 2`, `X` is `M by 2`, all entries are rational after a
common integral clearing, and the primitive anchor normalization is

\[
                         0\ne\det Y\in\mathbf Z.     \tag{1.2}
\]

The identity-anchor case is `Y=I_2`.  Let two legal dual polynomials
`P_1,P_2` produce evaluation matrices

\[
 \mathcal A=
 \begin{pmatrix}
 L_{a_0}P_1&L_{a_1}P_1\\
 L_{a_0}P_2&L_{a_1}P_2
 \end{pmatrix},qquad
 \mathcal B_u=\binom{L_uP_1}{L_uP_2}.                \tag{1.3}
\]

Duality gives `mathcal A Y+mathcal B X=0`.  Cauchy--Binet and (1.2)
therefore imply

\[
 |\det\mathcal A|
 \leq \binom M2\max_{u<v}|\det\mathcal B_{u,v}|
                         \max_{u<v}|\det X_{u,v}|.   \tag{1.4}
\]

If `H` bounds every entry of `X`, then

\[
 \log H\geq {1\over2}\left(
 \log|\det\mathcal A|-
 \log\max_{u<v}|\det\mathcal B_{u,v}|\right)
 -O(\log M).                                         \tag{1.5}
\]

This is valid for every legal dual pair.  Consequently the true exterior
dual capacity is the supremum

\[
 \mathfrak C_2={1\over2}\sup_{P_1,P_2}
 \left(\log|\det\mathcal A|-
 \log\max_{u<v}|\det\mathcal B_{u,v}|\right).        \tag{1.6}
\]

Restricting the supremum to pairs with distinct densities can only weaken
the lower bound.

## 2. Tropicalization with two densities

Let `L_s` be the principal scale, here `L_s=s^2`, and suppose

\[
 {1\over L_s}\log|P_{i,s}(x)|\longrightarrow V_i(x)
\]

away from the root support.  For point anchors, set

\[
 A_0=V_1(a_0)+V_2(a_1),\qquad
 A_1=V_1(a_1)+V_2(a_0).                              \tag{2.1}
\]

Define the anchor conditioning loss by

\[
 \kappa_A=\max(A_0,A_1)-
 \liminf_s{1\over L_s}\log|\det\mathcal A_s|\geq0. \tag{2.2}
\]

If `A_0` and `A_1` are unequal, the larger determinant monomial dominates
and `kappa_A=0`.  If they are equal, a phase or sign certificate is needed;
near cancellation is recorded exactly by `kappa_A`.  The admissible
nondegeneracy condition is

\[
                         \kappa_A=0.                 \tag{2.3}
\]

It is stronger than merely asking that the determinant be nonzero at each
finite `s`.

Equivalently, if `r_1,r_2` are the two anchor rows, then

\[
 |\det\mathcal A_s|=\|r_1\|_2\|r_2\|_2
                         |\sin\angle(r_1,r_2)|.       \tag{2.3a}
\]

After removing the known row scales, admissibility requires

\[
 -\log|\sin\angle(r_1,r_2)|=o(L_s),                  \tag{2.3b}
\]

or, in singular-value language, an exponentially negligible condition
loss.  A matrix can be invertible for every `s` and still violate (2.3b).
Such a matrix cannot support a main-rate exterior cancellation.

At two separated sample markers `c_0,c_1`, define

\[
 S_0=V_1(c_0)+V_2(c_1),\qquad
 S_1=V_1(c_1)+V_2(c_0).                              \tag{2.4}
\]

With no exponential cancellation in the sampled determinant, its rate is
`max(S_0,S_1)`.  Hence the rank-two exterior rate is

\[
 \gamma_2=\max(A_0,A_1)-\kappa_A-max(S_0,S_1).      \tag{2.5}
\]

This is the exact two-point/separated-support main-rate model.  It is a
difference of two assignment maxima, not a quadratic vector-energy
functional.

For labelled unsaturated sets `U_i`, let

\[
 m_i=\sup_{x\in U_i}V_i(x),\qquad
 g_i(a)=V_i(a)-m_i.                                  \tag{2.6}
\]

When distinct columns realizing the two suprema are available (or two
confluent jet columns are available at the same node), the largest sampled
wedge has rate `m_1+m_2`.  Formula (2.5) becomes

\[
 \gamma_2=max\{g_1(a_0)+g_2(a_1),
                 g_1(a_1)+g_2(a_0)\}-\kappa_A.      \tag{2.7}
\]

Thus the main rate is an additive assignment of scalar gaps.  Different
densities may make one assignment negative and the other positive, but
there is no additional exterior cancellation term.

## 3. Explicit separated-root model

Take

\[
 P_{1,n}(x)=(x-u)^{m_1n},\qquad
 P_{2,n}(x)=(x-v)^{m_2n},\quad u\ne v.               \tag{3.1}
\]

Then

\[
 V_1(x)=m_1\log|x-u|,\qquad
 V_2(x)=m_2\log|x-v|.                                \tag{3.2}
\]

The anchor determinant is exactly

\[
 \begin{split}
 D_n={}&(a_0-u)^{m_1n}(a_1-v)^{m_2n}\\
       &-(a_1-u)^{m_1n}(a_0-v)^{m_2n}.               \tag{3.3}
 \end{split}

If the absolute values of the two displayed bases differ, then

\[
 {1\over n}\log|D_n|\longrightarrow
 \max\{m_1\log|a_0-u|+m_2\log|a_1-v|,
         m_1\log|a_1-u|+m_2\log|a_0-v|\}.            \tag{3.4}
\]

Equality of the two bases is precisely the phase-sensitive boundary.  It
can make `D_n` vanish identically for some parity/sign patterns, so it is
not an admissible nondegenerate anchor without a separate certificate.

The identical formula at `c_0,c_1` proves (2.5) directly.  Notice that no
quantity involving `log|u-v|` occurs.  In particular there is no mutual
root interaction even when the two supports are separated.

## 4. Why Nikishin interaction is not free

A Nikishin-type vector equilibrium commonly contains a term such as

\[
 -I(\nu_1,\nu_2)
 =-\iint\log{1\over|x-y|}\,d\nu_1(x)d\nu_2(y).       \tag{4.1}
\]

At the polynomial level this is the principal logarithm of a resultant or
cross-Vandermonde product

\[
 \operatorname {Res}(P_1,P_2)
 =\prod_{P_1(u)=0}\prod_{P_2(v)=0}(u-v).             \tag{4.2}
\]

Neither the two-by-two evaluation determinant (3.3) nor Cauchy--Binet
(1.4) contains this resultant.  Introducing (4.2) by changing basis,
dividing a determinant, or passing to a high-rank biorthogonal ensemble
requires simultaneous accounting of

1. its Archimedean absolute value;
2. its finite-place content and denominators;
3. the condition number of the anchor change;
4. the square-root conversion from exterior minors to coefficient height.

Until an integral identity supplies all four, a negative mutual-energy term
is not part of the minimal Hermite--Pade capacity and cannot be credited as
a cancellation.

## 5. Universal no-go despite distinct-density trials

For the confluent anchors `e^(sz),z e^(sz)`, the legal dual space contains
the pair

\[
                         P_1=P,\qquad P_2=xP.        \tag{5.1}
\]

Its two root densities agree at principal scale, but (1.6) optimizes over
all pairs, not only distinct ones.  The exact identities

\[
 \det\begin{pmatrix}P(s)&P'(s)\\sP(s)&P(s)+sP'(s)
 \end{pmatrix}=P(s)^2                               \tag{5.2}
\]

and

\[
 (xP)^{(r)}(j)=jP^{(r)}(j)+rP^{(r-1)}(j)             \tag{5.3}
\]

show that a scalar jet ratio `epsilon` gives exterior ratio
`O(s epsilon^2)`.  Therefore

\[
                         \mathfrak C_2
       \geq-\log\epsilon-O(\log M+\log s).           \tag{5.4}
\]

The full-square scalar witness has

\[
 \epsilon\leq\exp\{-s^2/10+O(s\log s)\},            \tag{5.5}
\]

and (0.2) follows.

This is universal for (1.1)--(1.2): finding a different-density pair with
`gamma_2=0` does not refute (5.4).  Such a pair merely fails to detect the
already existing primal obstruction.  To escape, the primal model itself
must remove the common-density dual pair, abandon the primitive anchor
normalization, or change the coefficient-height target.  Each is a change
of theorem, not a vector-equilibrium improvement inside the present model.

## 6. Scope and next possible mechanism

The fixed-rank result does not rule out a growing-rank determinant complex
whose integral determinant lines contain a genuine cross-resultant and
whose adjacent primitive contents cancel it.  That would be a different
mechanism.  Its acceptance test is an exact all-place identity, not merely
a formal Nikishin energy with a favorable sign.

The minimal next model would need to exhibit

\[
 \text{primitive determinant quotient}
 =\text{cross-resultant}\times\text{subexponential unit}       \tag{6.1}
\]

while keeping the anchor smallest singular value
`exp(-o(s^2))`.  Without (6.1), the two-component vector balance supplies
no route around the scalar height obstruction.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_two_component_vector_equilibrium.py
```

The checker verifies the tropical assignment identity over exact rational
data, separated-root determinant asymptotics away from the phase boundary,
the phase-boundary cancellation example, and the absence of a cross-root
factor in the exact determinant.  All computations use constant-size or
linear-size integers.
