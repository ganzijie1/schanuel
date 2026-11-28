# Origin-jet dual minimum via short-relation observability

Date: 2026-11-28

## 0. Verdict

Let `J=J_T(A,B)` be the literal ordinary-coefficient origin-jet matrix and

```text
F=ker_Z J,                 k=rank F,
ell=lambda_1(F^*),         F^*=P_F Z^n.
```

The rank-one theorem needed by `JetKernelMaximumProjectedSlope` has the
following rigorous sufficient form.  Define the short-relation observability
radius

```text
rho_obs(F)=inf{H>=1:
  span_Q{v in F: ||v||_2<=H}=F_Q}.                  (0.1)
```

Then

```text
ell>=1/rho_obs(F),
mu_det(F)<=k rho_obs(F).                            (0.2)
```

Consequently the active projected-slope gate follows from the concrete,
same-lattice assertion

```text
ShortRelationObservability:
  rho_obs(F_T(A,B))<=exp(N^(1+o(1))).               (0.3)
```

This formulation removes three possible ambiguities.  The relations must be
integral relations in the literal coefficient metric; they need only span
over `Q`, not form an integral basis; and redundant translated packets are
allowed.  Thus (0.3) is strictly weaker than constructing a short primitive
Forney basis or bounding the last minimum of every local window.

The currently available estimates do not prove (0.3).  Bombieri--Vaaler at
height `exp(N^(1+o(1)))` leaves a possible short-space codimension
`N^(17/10+o(1))`.  A mesoscopic window supplies `A+1` independent relations
of logarithmic height `N^(19/20+o(1))`, but their translates are known to
span the global kernel only after replacing the short subspace by the whole
local kernel.  The missing assertion is exactly a finite block-Toeplitz
observability rank.

Two coordinate tools are now classified sharply.  The node Newton change
`W=1+X` and its inverse cost at most `2^B`, hence only
`N^(3/5+o(1))` in logarithmic height and are admissible.  By contrast, a
scalar order-`r` derivative breaker preserving the order-`T` kernel must
carry `(X-1)^r`; it uses spectral degree at least `r`.  The present possible
missing additive-channel depth has power `23/20`, while the entire spectral
degree has power `3/5`.  Therefore scalar Krawtchouk/Newton propagation
cannot close the present observability defect.  A matrix-channel,
multiscale, or genuinely quotient-cancelling inequality is required.

The active confluent-minor construction supplies the matching lower
benchmark

```text
log mu_det(F)>=N^(9/10+o(1)),                       (0.4)
```

but neither it nor the present audit gives a counterexample to the exponent
one ceiling.

```text
DUAL_MINIMUM_FROM_SHORT_RELATION_OBSERVABILITY:      PROVED
ALL_RANK_PROJECTED_SLOPE_FROM_RHO_OBS:               PROVED
INTEGRAL_BASIS_REQUIRED:                             FALSE
RATIONAL_SPAN_OF_LITERAL_SHORT_RELATIONS_SUFFICIENT: TRUE
NODE_NEWTON_TRANSFORM_LOG_COST_EXPONENT:             3/5
BV_SHORT_SPACE_POSSIBLE_CODIMENSION_EXPONENT:        17/10
MESOSCOPIC_FIRST_A_PLUS_ONE_MINIMA_EXPONENT:          19/20
POSSIBLE_MISSING_CHANNEL_DEPTH_EXPONENT:             23/20
SCALAR_HIGH_ORDER_BREAKER_MINIMUM_DEGREE:             r
ACTIVE_CONFLUENT_BAD_SLOPE_LOWER_EXPONENT:            9/10
SHORT_RELATION_OBSERVABILITY_AT_EXP_N:                OPEN
JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                   OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. The exact dual argument

Every `x in F^*` is an integral functional on `F`: for every `v in F`,

```text
<x,v> in Z.                                         (1.1)
```

Suppose vectors of norm at most `H` span `F_Q`.  If `0!=x in F^*`, at least
one such vector `v` has `<x,v>!=0`; otherwise `x` vanishes on `F_Q`.  Hence

```text
1<=|<x,v>|<=||x||_2 ||v||_2<=H||x||_2.             (1.2)
```

Taking the minimum over nonzero `x` and then the infimum over admissible `H`
proves the first inequality in (0.2).  The already proved projected-quotient
duality and Minkowski estimate give

```text
1/ell<=mu_det(F)<=k/ell,                            (1.3)
```

and the second inequality follows.

Notice that no saturation index of the span of the short vectors occurs in
(1.2).  Rational spanning is sufficient because a nonzero real functional
cannot vanish on a rational spanning set.  This is why redundant short
packets remain a viable route even though primitive Forney reduction fails.

The converse is not asserted.  A lower bound for `ell` alone need not give a
small vector detecting every primitive functional, because solving
`<x,v>=1` also contains an affine covering problem inside `ker x`.

## 2. Translation packets give the right callable theorem

Write `m=A+1`, use a local node window of width `W`, and identify a relation
with the polynomial column

```text
c(X)=(sum_(j<W)c_(i,j)X^j)_(0<=i<m).
```

Translation by one node is multiplication by `X` and is an integral
Euclidean isometry after embedding into the larger coefficient box.  Let
`U_W(H)` be the rational span of the local integral relations of norm at
most `H`.  If

```text
span_Q{X^a U_W(H):0<=a<=B-W+1}=F_Q,                (2.1)
```

then every spanning vector in (2.1) still has norm at most `H`; therefore
`rho_obs(F)<=H` and (0.2) closes the rank-one and all-rank slope gates.

For the full local kernel, (2.1) is a theorem: the translation code has
balanced Forney indices `floor(T/m),ceil(T/m)`.  For the canonical short
subspace it is the unresolved finite block-Toeplitz rank condition.  This
is a genuine weakening of the old request for a short basis.  It permits
many more than `k` vectors and permits different windows to observe
different quotient directions.

## 3. Exponent ledger

On the active schedule,

```text
m=N^(6/5+o(1)),     B=N^(3/5+o(1)),
T=N^(27/20+o(1)),   k=N^(9/5+o(1)).                 (3.1)
```

The homogeneous determinant/product ledger has logarithmic size
`N^(27/10+o(1))`.  At the target cutoff `log H=N^(1+o(1))`, the elementary
product-to-short-span lemma leaves codimension at most

```text
N^(27/10-1+o(1))=N^(17/10+o(1)).                   (3.2)
```

For the audited mesoscopic width `W=N^(11/20+o(1))`, the first `m`
successive minima have logarithmic exponent

```text
27/10-7/4=19/20,                                    (3.3)
```

so these relations are genuinely below the exponent-one target.  Dimension
alone, however, permits the short space to miss as many as

```text
(T+N^(17/10))/W=N^(23/20+o(1))                     (3.4)
```

polynomial channels.  This is the exact quantitative gap between the
available BV packet and (2.1).

The minimal-window Forney basis does not repair it.  Primitive confluent
minor ratios force at least one generator in every such spanning family to
have logarithmic height `Omega(T)=N^(27/20+o(1))`.  Compressing the redundant
short family back to `m` minimal generators therefore destroys the target
bound.

## 4. Newton, Krawtchouk, and scalar propagation

The integral node-coordinate substitution

```text
W=1+X,
W^j=sum_(a<=j) binom(j,a)X^a,
X^j=sum_(a<=j)(-1)^(j-a)binom(j,a)W^a              (4.1)
```

has row-sum norm at most `2^B` in both directions.  Its logarithmic metric
cost is `O(B)=N^(3/5+o(1))`, safely below `N`.  Thus finite differences,
Krawtchouk orthogonalization in the node variable, and Stirling--Bockstein
normal form may be used without losing the target merely because of the
node basis change.

They do not supply the missing rank.  Put

```text
delta=partial_Z+X partial_X.
```

If a scalar operator `M(X)delta^r` maps every order-`T` germ back to an
order-`T` germ, apply it to `z^T`.  Its `r`-th derivative has exact order
`T-r`, so `M(e^z)` must vanish to order at least `r`.  Since `e^z-1` is a
local parameter,

```text
(X-1)^r divides M(X),       hence deg M>=r.          (4.2)
```

Closing the defect (3.4) this way would require spectral degree with power
`23/20`, but only degree `B=N^(3/5+o(1))` exists.  This rules out the entire
scalar high-order Newton/Krawtchouk breaker class at the current BV defect,
including divided derivatives: division changes coefficient size, not the
order divisibility in (4.2).

Sobolev orthogonal polynomials still give the exact Christoffel description
of individual quotient norms, but their ordinary real orthogonality does
not prove (2.1): it does not control the primitive integral span of all
relations below the cutoff.  A useful positive theorem must add one of:

1. a matrix-channel breaker that lowers many additive channels with only
   `O(B)` spectral degree;
2. a multiscale Toeplitz observability theorem showing that canonical short
   spaces at different widths have no common annihilator;
3. an arithmetic Sobolev uncertainty theorem directly excluding a nonzero
   integral functional annihilating every relation of height `exp(N^(1+o(1)))`.

## 5. Status

The reduction (0.2)--(0.3) is rigorous and lives on the exact lattice and
metric consumed downstream.  It also explains why determinant-line control
is insufficient: a determinant bounds the product of relation lengths,
whereas `rho_obs` asks whether the short shell detects every dual direction.

No current estimate proves (2.1), and no active-parameter family is known
with `rho_obs>=exp(N^(1+c))`.  Thus this audit neither proves nor disproves
`JetKernelMaximumProjectedSlope`; it identifies the exact remaining
discrete-uncertainty statement and eliminates scalar high-order propagation
as a way to obtain it from the present codimension bound.

## 6. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_dual_short_relation_observability.py
```

The checker verifies (0.2) on exact lattices, verifies rational spanning is
enough even at nontrivial ambient index, checks the node-transform norm, the scalar
degree obstruction on symbolic germs, and every active exponent in Section
3.
