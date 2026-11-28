# Same-P two-node residual factors and the curve-conditioned elimination barrier

Date: 2026-11-28

## 0. Verdict

The fact that the fixed-node residual factors at `c=2` and `c=3` come from
the same polynomial `P` does not, by itself, reduce the ordinary
curve-elimination degree.  At the natural `AB/K` scale the two residual
divisors can still be prescribed independently inside one `P`.

The correct curve-dependent scalar for two univariate factors is the
iterated resultant

\[
 \mathcal E_G(H_2,H_3)
 =\operatorname{Res}_U\left(
 H_2(U),\operatorname{Res}_V(G(U,V),H_3(V))
 \right).                                         \tag{0.1}
\]

It genuinely uses the hypothetical relation curve `G`; deleting `G` deletes
the object.  If `G` has bidegree `(g_U,g_V)` and the residual degrees are
`q_2,q_3`, then (0.1) is multihomogeneous of degrees

\[
 g_Uq_3\quad\hbox{in }H_2,
 \qquad g_Vq_2\quad\hbox{in }H_3.                 \tag{0.2}
\]

These degrees are not removable powers or contents.  For every fixed
irreducible relation curve with positive `U`-degree there is a primitive
input family on which

\[
 \log|\mathcal E_G(H_{2,M},H_3)|
 =\Omega_G(q_3\log M).                            \tag{0.3}
\]

Thus an ordinary joint subresultant, Koszul determinant, or mapping-cone
determinant still pays

\[
 (AB/K)\log H(P),                                 \tag{0.4}
\]

whose Roy exponent is `1+t_0+t_1-s_0>u`.

```text
SAME_P_ARBITRARY_TWO_DIVISORS_BELOW_CAPACITY:       PROVED
EXACT_TWO_NODE_GCD_REALIZATION_SMALL_CASES:         PROVED
CURVE_G_USED_ESSENTIALLY_IN_JOINT_SCALAR:           YES
G_CHANGES_INCIDENCE_NOT_PRIMITIVE_MULTIDEGREE:      PROVED_ORDINARY_CONE
ROY_GRID_TWO_TRANSVERSE_DIRECTIONS:                 FALSE_AT_TARGET
JOINT_RESULTANT_MULTIDEGREE_LINEAR_IN_RESIDUAL:     PROVED
PRIMITIVE_SATURATION_REMOVES_RESIDUAL_MULTIDEGREE:  FALSE
SAME_P_FIXED_NODE_SECOND_GATE:                      NO_GO_FORMAL_ONLY
ROY_SMALLNESS_CONDITIONED_G_MAPPING_CONE:           OPEN
SCHANUEL_PROVED:                                    FALSE
```

The qualification `FORMAL_ONLY` is important.  This audit rules out a
compression derived only from same-`P`, two fixed nodes, subresultant
functoriality, and ordinary curve elimination.  It does not rule out a new
theorem which uses the numerical Roy smallness on the full translated grid
before forming the `G`-mapping cone.

## 1. The precise two-node objects

Let

\[
 D=\partial_Z+W\partial_W,
 \qquad q_{c,k}(Z)=(D^kP)(Z,c),\quad 0\le k<K,     \tag{1.1}
\]

and

\[
 H_c=\gcd_Z(q_{c,0},\ldots,q_{c,K-1}),
 \qquad c\in\{2,3\}.                              \tag{1.2}
\]

The multiplicity estimate gives

\[
 \deg H_c=O(AB/K).                                 \tag{1.3}
\]

After the conjectural primitive fixed-node certificate bound, one hopes to
obtain a very small value attached to `H_2(log 2)` and another attached to
`H_3(log 3)`.  These two values cannot be combined relation-free: that would
contradict the unconditional existence of Roy-small auxiliary polynomials.
Under the contradiction hypothesis one must retain

\[
 G(x,y)=0,
 \qquad (x,y)=(\log2,\log3),                       \tag{1.4}
\]

inside the algebraic endpoint.  Formula (0.1), or the equivalent Koszul
determinant of `(H_2(U),H_3(V),G(U,V))`, is the minimal literal endpoint.

## 2. Same-P does not couple the residual divisors below capacity

Let `V_(A,B)` be the integer/rational coefficient space of bidegree at most
`(A,B)`, of dimension

\[
 R=(A+1)(B+1).                                     \tag{2.1}
\]

Fix arbitrary monic polynomials `J_2,J_3` of degrees `q_2,q_3`.  Consider
the linear conditions

\[
 J_c(Z)\mid(D^kP)(Z,c),
 \quad c=2,3,\quad0\le k<K.                       \tag{2.2}
\]

For each `(c,k)`, reduction modulo `J_c` has `q_c` coefficients.  Therefore
(2.2) imposes at most

\[
 K(q_2+q_3)                                        \tag{2.3}
\]

homogeneous linear conditions on `P`.  This proves:

> If `K(q_2+q_3)<R`, a nonzero rational, hence after clearing denominators
> integer, polynomial `P` satisfies (2.2) for any prescribed pair
> `(J_2,J_3)`.

In particular `J_c|H_c`.  This statement does not rely on root separation,
and the coefficients and roots of `J_2,J_3` are independent parameters.

In the active regime `K>B`, choose

\[
 q_2\asymp q_3\asymp {AB\over K}.                 \tag{2.4}
\]

with a sufficiently small fixed constant so that (2.3) holds.  Then
`q_c<A`, so the prescribed divisors fit the `Z`-degree.  Thus the shared
source `P` still contains a product-size open family of two independent
residual divisors at exactly the multiplicity-forest scale.

The lemma guarantees divisibility.  Equality with the full gcd is a Zariski
open nondegeneracy condition after the divisors have been imposed.  The
checker gives exact bidegree `(5,3)`, `K=3` examples where

\[
 H_2=Z^2+5Z+7,
 \qquad H_3=(Z-4)^2                               \tag{2.5}
\]

hold with equality, and exact split-root examples with independently moved
root sets.  Consequently extra gcd factors are not forced by same-`P`.

## 3. The genuine G-dependent mapping-cone determinant

Let `deg H_2=q_2`, `deg H_3=q_3`, and let `G` have bidegree `(g_U,g_V)`.
First form

\[
 R_3(U)=\operatorname{Res}_V(G(U,V),H_3(V)).       \tag{3.1}
\]

Generically,

\[
 \deg_U R_3=g_Uq_3,                                \tag{3.2}
\]

and `R_3` is homogeneous of degree `g_V` in the coefficients of `H_3`.
The outer resultant then proves (0.2): scaling `H_2` by `s` and `H_3` by
`t` gives

\[
 \mathcal E_G(sH_2,tH_3)
 =s^{g_Uq_3}t^{g_Vq_2}\mathcal E_G(H_2,H_3).       \tag{3.3}
\]

The same multidegrees are the determinant-of-cohomology degrees of the
bihomogeneous Koszul complex on `P^1 x P^1`.  Replacing Sylvester matrices by
a mapping cone changes the presentation, not these Euler/intersection
numbers.

Over the root cover, in the simplest bidegree `(1,1)` case, the scalar is,
up to leading coefficients and sign,

\[
 \prod_{i=1}^{q_2}\prod_{j=1}^{q_3}G(\alpha_i,\beta_j). \tag{3.4}
\]

This also shows why the object retains the hypothetical curve: every factor
is an evaluation of `G`.  It shows equally clearly that independently moving
the two residual root sets supplies no common bulk for a formal mapping cone
to cancel.

## 4. A height-forcing family for every hypothetical relation curve

The preceding multidegree is not merely a pessimistic upper-bound artifact.
Let `G` be the primitive irreducible polynomial from (1.4).  It must have
positive `U`-degree.  Otherwise `G` would be a nonzero integer polynomial in
`V` vanishing at the transcendental number `y=log 3`.

Choose distinct integers `b_1,...,b_(q_3)` for which `G(U,b_j)` has full
positive `U`-degree.  This excludes only finitely many integers.  Write

\[
 \prod_{j=1}^{q_3}G(U,b_j)=cR(U),                 \tag{4.1}
\]

where `R` is primitive.  If `g_U=deg_U G`, then

\[
 r:=\deg R=g_Uq_3.                                \tag{4.2}
\]

For `q_2>=r+1` and positive integer `M`, set

\[
 H_3(V)=\prod_{j=1}^{q_3}(V-b_j),                  \tag{4.3}
\]

\[
 H_{2,M}(U)=U^{q_2-r}R(U)+M.                       \tag{4.4}
\]

Both polynomials are primitive, and `H_3` is squarefree.  Equation (4.4) is
primitive because the
shifted nonconstant coefficient block is the primitive coefficient vector
of `R`, while `M` occupies the constant coordinate.

The two resultants factor exactly:

\[
 \operatorname{Res}_V(G,H_3)
 =\pm cR(U),                                       \tag{4.5}
\]

and

\[
 \operatorname{Res}_U(H_{2,M},R)
 =C_R M^r                                         \tag{4.6}
\]

for a fixed nonzero integer `C_R` up to a harmless leading-coefficient
power.  Hence

\[
 |\mathcal E_G(H_{2,M},H_3)|
 =C_{G,q_2,q_3}|M|^r,                              \tag{4.7}
\]

where the nonzero prefactor is independent of `M`.  Consequently

\[
 \log|\mathcal E_G|
 =g_Uq_3\log M+O_G(q_2+q_3).                      \tag{4.8}
\]

The use of distinct `b_j` is deliberate: the linear residual-degree factor
survives after squarefree/radical reduction and cannot be dismissed as a
power caused by a repeated root.

This construction uses the actual hypothetical `G`, not a fake linear
curve.  By Section 2 the pair `(H_(2,M),H_3)` can simultaneously be inserted
as divisors of the two fixed-node derivative gcds of one `P` whenever
`K(q_2+q_3)<R`.

Thus primitive input factors and common origin do not remove the linear
residual-degree multiplier.  The factor in (4.7) is the primitive incidence
resultant itself, not an artificial power arising from a nonprimitive
Sylvester presentation.

## 5. Roy exponent ledger

At the multiplicity-forest scale put

\[
 q_2,q_3=N^{\ell+o(1)},
 \qquad \ell=t_0+t_1-s_0,                         \tag{5.1}
\]

and let the original coefficient logarithmic height have scale `N`.  The
ordinary joint mapping-cone cost forced by (0.2) or (4.8) has power

\[
 N^{1+\ell+o(1)}
 =N^{1+t_0+t_1-s_0+o(1)}.                         \tag{5.2}
\]

Roy admissibility gives

\[
 1+t_0+t_1-s_0>u.                                 \tag{5.3}
\]

Therefore the second gate is not closed by replacing two ordinary
resultants with one joint subresultant or one ordinary Koszul mapping cone.
The intersection multidegrees conserve the same supercritical budget.

## 6. Why this does not create a relation-free contradiction

The no-go scalar (0.1) and the family in Section 4 depend essentially on
`G`.  No claim is made that a short certificate exists after deleting the
relation curve.  Therefore this audit respects the logical boundary imposed
by the unconditional Roy auxiliary polynomial.

Conversely, merely placing a formal `G`-row beside relation-free fixed-node
certificates does not help.  If the proof estimates an ordinary determinant
after the rows are separated, (0.2) is unavoidable.  A successful theorem
must use `G(x,y)=0` and Roy smallness before this separation.

## 7. Smallest surviving target

There is one further restriction on this surviving direction.  At the
selected point `x=log 2`, define

\[
 T_UP(Z,W)=P(Z+U,2W).                               \tag{7.1}
\]

After setting `U=x`, this is the analytic flow `exp(xD)P`.  Therefore the
translated Roy indices satisfy

\[
 (D^kP)(mx+y,3\,2^m)=f^{(k)}(mx),
 \qquad f(t)=P(y+t,3e^t).                           \tag{7.2}
\]

The indices `(m,k)` are confluent Hermite samples of one one-parameter
exponential-polynomial flow, not two transverse directions.

The relation curve does not algebraize this analytic identity.  In the
coordinate ring `Q[U,V]/(G)`, the equation `G(U,V)=0` does not imply
`e^U=2`, and hence does not imply

\[
 T_U=\exp(UD).                                      \tag{7.3}
\]

This answers the primitive-content question precisely:

* adjoining `G` genuinely changes the incidence object and prevents the
  argument from becoming relation-free;
* in the ordinary Koszul/Sylvester cone it does not create a primitive
  content cancellation, as the multidegrees (0.2) and squarefree family of
  Section 4 prove;
* at the selected analytic point it only restricts where the same one-flow
  Hermite samples are evaluated; it does not turn the grid into an
  additional transverse rank.

Thus a future proof cannot claim a saving by multiplying an `m`-direction
and a `k`-direction.  It must prove an actual primitive Smith/Pluecker
improvement for the one-flow confluent Hermite block after reduction modulo
`G`.

The result leaves one sharply delimited possibility:

> Construct a Roy-smallness-conditioned mapping cone on the quotient
> `Z[U,V]/(G)` using the full translated/Hasse grid, and prove that its common
> bulk cancels before the residual factors are emitted as independent
> univariate polynomials.

Such a theorem must fail if any of the following are removed:

1. the actual equation `G(x,y)=0`;
2. the selected numerical Roy-small vector;
3. the growing translated node family;
4. the unsplit invariant-Hasse block.

Fixed nodes `c=2,3` and same-`P` labels alone are insufficient.  This agrees
with the existing full-orbit qualitative unit-ideal theorem: the first real
overdetermination occurs when the product of orbit length and jet order
exceeds the coefficient dimension, not at two fixed nodes.

The one-flow identity and its exact sampling determinant are audited in
`ROY-GRID-ONE-FLOW-HERMITE-COLLAPSE.md`.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h3_same_p_two_node_joint_elimination.py
```

The checker verifies exact two-node divisibility ranks and gcds, arbitrary
movement of the two root sets in small cases, the curve-dependent iterated
resultant, its multihomogeneous scaling, and the `M^(rq_3)` height-forcing
family.
