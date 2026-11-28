# Inhomogeneous affine-congruence Roy selection audit

Date: 2026-11-28

## 0. Verdict

Let `Lambda_N` be the saturated, origin-filtered coefficient lattice of rank
`d_N`, let `K_N` be the balanced Roy short body, and let

```text
G_N subset Lambda_N/16 Lambda_N
```

be the filtered good residue classes carrying the required orbit Smith mark.
The exact selection invariant is

```text
rho_G(K_N)=min_(a mod 16 in G_N) min_(z in Lambda_N)
             ||a+16z||_(K_N).                         (0.1)
```

Here `||.||_(K_N)` is the Minkowski gauge.  The desired intersection exists
if and only if `rho_G(K_N)<=1`.  This target-specific affine minimum, not the
ordinary successive minima of `K_N`, is the sharp condition.

The standard homogeneous data do not imply (0.1).  For

```text
Lambda=Z^d,       K={x: ||x||_1<=1},
a=(8,...,8) mod 16,
```

all ordinary successive minima of `(K,Lambda)` equal one, but

```text
min_(z in Z^d) ||a+16z||_1=8d.                       (0.2)
```

Thus even full short rank and `lambda_d=1` can miss a prescribed mod-16
class by a factor linear in dimension.  Arbitrarily large volume in other
directions does not repair one thin congruence-detecting direction.

There are two rigorous positive routes.

1. **Covering route.**  Jarnik's inequality gives

   ```text
   rho_16(K,Lambda)
     <= mu(K,16 Lambda)
      =16 mu(K,Lambda)
     <=8 sum_(i=1)^d lambda_i(K,Lambda).              (0.3)
   ```

   Hence `8 sum lambda_i<=1` covers every mod-16 class.  This is sharp on
   the `l1` example up to equality.  Current Roy theory does not control
   the missing last minima at this scale.

2. **Same-packet affine route.**  If actual same-owner Roy columns satisfy

   ```text
   R_i in epsilon_i K_N,
   a == sum_i t_i R_i (mod 16 Lambda_N),
   t_i in {-8,-7,...,7},
   sum_i |t_i| epsilon_i <=1,                         (0.4)
   ```

   then `P_N=sum t_i R_i` lies in `K_N` and in the desired cylinder.  This
   is the minimal constructive input: a mod-16 hit plus *shrunk-body slack*
   on the same labelled columns.  If merely `R_i in K_N`, the conclusion is
   only `P_N in 8s K_N`, where `s` is the packet size.

Passing from `Lambda_N` to `16 Lambda_N` costs exactly
`d_N log 16` in the volume/determinant ledger.  With the active
`d_N=N^(9/5+o(1))`, this is below the coefficient-count logarithm
`N^(14/5+o(1))`.  It is therefore harmless as volume entropy.  It is not
harmless if an argument converts `16^d` into a pointwise height multiplier:
`d_N=N^(9/5)` is larger than the analytic smallness exponent
`N^(27/20)`.  A valid construction must instead output one bounded
combination as in (0.4), or a covering dilation `C_N` with
`log C_N=o(N^(27/20))`.

The current corpus supplies neither (0.3) nor (0.4).  Its characteristic-
zero independent vectors may all reduce into the wrong submodule, and no
uniform final-minimum or coset discrepancy estimate is known.  Therefore
the affine cylinder gate remains open, but it now has a sharp same-object
interface at one scale and over H12 windows.

```text
AFFINE_CYLINDER_EXACT_INVARIANT:                       rho_G
AFFINE_CYLINDER_HIT_IFF_RHO_G_LE_ONE:                 PROVED
VOLUME_ENTROPY_COST_MOD16:                            d*log(16)
VOLUME_ENTROPY_COST_SUBCRITICAL:                      TRUE
POINTWISE_16_POWER_HEIGHT_COST_SUBCRITICAL:           FALSE
ORDINARY_SUCCESSIVE_MINIMA_FORCE_TARGET_COSET:        FALSE
LAMBDA_D_LE_ONE_FORCE_TARGET_COSET:                   FALSE
JARNIK_ALL_COSET_SUFFICIENT_CONDITION:                8*sum(lambda_i)<=1
DUAL_RESIDUE_WIDTH_OBSTRUCTION:                       PROVED
SAME_PACKET_SHRUNK_BODY_AFFINE_SELECTION:             PROVED
UNSHRUNK_PACKET_PRESERVES_LITERAL_K_N:                FALSE
POLYNOMIAL_PACKET_PRESERVES_SMALLNESS_EXPONENT:       TRUE
CURRENT_ROY_LAST_MINIMUM_BOUND_AT_REQUIRED_SCALE:     OPEN
CURRENT_ROY_MOD16_COSET_DISCREPANCY:                  OPEN
SINGLE_SCALE_FILTERED_AFFINE_ROY_SELECTION:           OPEN
WINDOW_HITTING_FILTERED_AFFINE_ROY_SELECTION:         OPEN
STRONG_H12_EVERY_SCALE_AFFINE_ROY_SELECTION:          OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact affine minimum and compatibility

Fix a full-rank lattice `Lambda` in `V=Lambda tensor R`, a closed balanced
convex body `K` with nonempty interior, and `q=16`.  For a residue
`a in Lambda/qLambda`, define

```text
rho_a(K;qLambda)=min_(z in Lambda) ||a+qz||_K.        (1.1)
```

This is independent of the representative of `a`.  For a set `G` of good
residues, put `rho_G=min_(a in G)rho_a`.  Then

```text
K intersects union_(a in G)(a+qLambda)
if and only if rho_G<=1.                              (1.2)
```

Before geometry, the residue must be algebraically compatible with the
exact origin filtration.  If `Lambda_N=ker J_T` is saturated, the relevant
good set is

```text
G_N=G_16^mark intersect ker(J_T mod 16).              (1.3)
```

The earlier `P_*` residue is excluded already at (1.3).  The filtered seed
proves that a good class can exist in a finite model; it does not bound its
affine minimum in the production body.

## 2. Covering radius and successive minima

Let

```text
mu(K,Lambda)=inf{r>0: Lambda+rK=V}
```

and let `lambda_1<=...<=lambda_d` be the successive minima.  Scaling the
lattice gives the exact identity

```text
mu(K,qLambda)=q mu(K,Lambda).                         (2.1)
```

The discrete coset radius

```text
rho_q(K,Lambda)=max_(a in Lambda/qLambda) rho_a(K;qLambda)
```

is at most `mu(K,qLambda)`.  Jarnik's inequality therefore yields

```text
rho_q <= q/2 sum_i lambda_i <= qd/2 lambda_d.         (2.2)
```

For `q=16`, either

```text
8 sum_i lambda_i<=1                                  (2.3)
```

or the stronger but simpler `8d lambda_d<=1` is sufficient for every
residue class.  These are sufficient, not necessary, for the flexible good
set `G_N`; a target-specific estimate of `rho_G` can be much cheaper.

The all-coset bound is sharp in its dimensional dependence.  In the `l1`
unit ball, `lambda_i=1` and the class `(8,...,8)` has affine minimum `8d`,
so equality holds in (2.2).

One may also use transference.  General Banaszczyk-type bounds have the
shape

```text
mu(K,Lambda) lambda_1(K^o,Lambda^*) <= C d log(2d),   (2.4)
```

with better constants for Euclidean/ellipsoidal bodies.  Thus a sufficiently
large shortest dual norm can prove covering.  This does not follow from a
large primal volume.  The Roy body has extremely thin evaluation directions,
which are precisely candidates for short dual covectors.

Flatness gives the contrapositive formulation.  If a translate of `K`
contains no point of `qLambda`, then it has a bounded lattice width in some
nonzero direction of `(qLambda)^*`.  Hence any flatness-based proof must
control every congruence-detecting dual direction, not just most primal
directions.

## 3. A dual obstruction and two counterexamples

For `y in Lambda^*`, let

```text
h_K(y)=max_(x in K) y(x),
delta_q(y,a)=dist(y(a),qZ).                           (3.1)
```

If `x=a+qz` belongs to `K`, then

```text
delta_q(y,a)<=h_K(y)                                  (3.2)
```

for every dual vector `y`.  Therefore one dual row with
`h_K(y)<delta_q(y,a)` certifies disjointness.  This is particularly useful
for Roy bodies because an evaluation/jet row may have exponentially small
support on `K_N` while taking a nonzero residue on `a`.

Two models isolate the failures of homogeneous reasoning.

**Full successive-minimum model.**  For the `l1` unit ball, the unit vectors
show `lambda_d=1`, but (0.2) misses the target by `8d`.

**Arbitrarily large-volume model.**  Let

```text
K=[-1/2,1/2] x [-M,M]^(d-1),
a=e_1 mod 16.
```

Then `K` misses `a+16Z^d` for every `M`, while its volume tends to infinity.
It also contains `d-1` arbitrarily strong independent lattice directions.
Thus volume and near-full short rank can be concentrated entirely away from
the one affine direction that matters.

Minkowski and Blichfeldt do not fix this: they produce a nonzero homogeneous
difference in `qLambda`, not a point in a preassigned translate.

## 4. Same-owner packet theorem

Suppose `R_1,...,R_s` are actual integral coefficient vectors, all carrying
the same Roy evaluation map, origin filtration, and relative-edge object
key.  Let

```text
R_i in epsilon_i K,
a == sum_i t_i R_i mod qLambda,
|t_i|<=q/2.
```

Balanced convexity gives

```text
sum_i t_i R_i in (sum_i |t_i|epsilon_i) K.           (4.1)
```

Hence (0.4) proves literal membership in `K`.  No division by coefficient
content is permitted afterward, because it may change the residue.

If only `R_i in K`, (4.1) gives the dilation `(q/2)s K`.  For
`s=N^(O(1))`, this multiplies every common analytic halo bound by only a
polynomial and changes its logarithm by `O(log N)`.  Therefore it preserves
an estimate of the form

```text
exp(-c N^u+o(N^u))                                   (4.2)
```

and its exponent `u`, but it does not preserve the literal normalized body.
To use a theorem whose threshold is exactly `K`, the packet must first be
constructed in `K/((q/2)s)` or with the weighted slack in (0.4).

This route avoids paying `q^d` as a pointwise multiplier.  The only direct
combination cost is `sum |t_i|`, and its logarithm is harmless for a
polynomial-size packet.

## 5. Theta-series and discrepancy alternative

There is an exact Poisson criterion which can replace covering.  Let
`f>=0` be supported in `K`, with absolutely summable Fourier transform.
For `L=qLambda`, Poisson summation gives

```text
sum_(x in a+L) f(x)
 =1/det(L) sum_(y in L^*) hat(f)(y) exp(2 pi i <y,a>). (5.1)
```

Consequently

```text
hat(f)(0) > sum_(0!=y in L^*) |hat(f)(y)|            (5.2)
```

implies that every coset meets `K`.  For one chosen good class, phase
cancellation in (5.1) can give a weaker target-specific criterion.  A
Gaussian theta series needs an additional tail estimate outside `K`, since
a Gaussian is not compactly supported.

Condition (5.2) is a genuine quotient-equidistribution input.  No such dual
Fourier-tail estimate is currently known for the thin Roy body.  Merely
counting many total lattice points controls the average over residues, not
the chosen good residue.

## 6. Cost ledger

The sublattice `qLambda` has determinant `q^d det Lambda`; hence a volume
argument loses

```text
log(det(qLambda)/det(Lambda))=d log q.                (6.1)
```

At the active ranks,

```text
d_N=N^(9/5+o(1)),
log(volume budget)=N^(14/5+o(1)),
analytic smallness scale=N^(27/20+o(1)).              (6.2)
```

Thus (6.1) is subcritical in the volume ledger because `9/5<14/5`.
However `9/5>27/20`.  An algorithm that clears the affine condition by a
multiplicative height `q^d` destroys the analytic margin.  The distinction
between entropy and point height is mandatory.

For a covering proof with dilation

```text
C_N=8 sum_i lambda_i(K_N,Lambda_N),                   (6.3)
```

the analytic loss is `log C_N`.  It is harmless if `C_N=N^(O(1))`, but can
be fatal if an uncontrolled last minimum is `exp(cN^(27/20))` or larger.
The current near-full-rank theorem leaves exactly such uncontrolled thin
directions, so it gives no usable bound for (6.3).

## 7. Single-scale and window interfaces

The exact one-scale theorem needed by the assembly is:

```text
AffineRoySelection(N):
  G_N is nonempty in the actual filtered lattice;
  one based same-owner packet Phi_N:(Z/16)^s -> Lambda_N/16Lambda_N
  meets G_N;
  its centered lift satisfies sum |t_i|epsilon_i<=1;
  the resulting P_N retains the analytic minor bound and marked edge.
                                                               (7.1)
```

Equivalently, one may replace the packet clauses by the direct sharp bound
`rho_G(K_N)<=1` plus a constructive owner map.

There are two distinct window quantifiers.

```text
WindowHit:
  for every sufficiently large Z, there exists
  N in [Z,Z^(3/2)] satisfying (7.1).                  (7.2)
```

This is the weakest subsequence supply used in the current Schanuel ledger.
The literal analogue of Rubinstein's H12 is stronger:

```text
StrongH12AffineSupply:
  for arbitrarily large Z and every N in [Z,Z^(3/2)],
  (7.1) holds with packet-size, shrinkage, halo, inverse-minor,
  and comparison constants chosen uniformly before N.          (7.3)
```

Neither pointwise existence at isolated scales nor a different packet at
each ledger proves (7.2) or (7.3).  The mod-16 map, the analytic halo, and
the relative-edge consumer must remain attached to the same labelled
columns.  Current results prove neither window statement.

## 8. Minimal additional input

The least new input is not full covering of every residue.  It is either:

```text
TargetAffineMinimum:
  rho_(G_N)(K_N)<=1 with a based witness;             (8.1)
```

or the more constructive:

```text
ShrunkPacketMod16Hit:
  image(Phi_N) intersects G_N and a centered preimage t satisfies
  sum |t_i|epsilon_i<=1.                              (8.2)
```

A quotient discrepancy estimate proving positivity of (5.1) for one class
is another valid supplier.  Characteristic-zero rank, total volume,
ordinary successive minima at scale one, and random combinations without a
proved mod-16 image do not imply any of (8.1)--(8.2).

## Sources

- Jarnik's covering inequality is stated with proof in standard
  geometry-of-numbers notes; see [Geometry of Numbers, section 1.5](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf).
- W. Banaszczyk, [Inequalities for convex bodies and polar reciprocal
  lattices in R^n](https://doi.org/10.1007/BF02574039), *Discrete &
  Computational Geometry* 13 (1995), 217--231.
- For current covering/flatness context, see B. Letwin, V. Reis and
  T. Rothvoss, [Strongly log-concave measures and lattices](https://arxiv.org/abs/2610.29238).

