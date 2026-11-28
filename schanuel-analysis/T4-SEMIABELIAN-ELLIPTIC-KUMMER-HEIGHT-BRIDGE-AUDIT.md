# T4 semiabelian and elliptic Kummer-height bridge audit

Date: 2026-11-27

## 0. Result

Neither an elliptic Neron--Tate height nor a standard semiabelian or
generalized-Jacobian height supplies the missing canonical rank-two positive
owner for the literal Kummer labels `2,3`.

There are two individually valid constructions, but they have complementary
defects.

```text
P1 with three marked points:
    canonical two-dimensional torus owner and periods log(2),log(3),
    but abelian Jacobian rank zero and no Neron--Tate polarization.

elliptic curve of positive Mordell--Weil rank:
    canonical positive Neron--Tate form on chosen independent points,
    but no functorial algebraic map from G_m carrying 2,3 to those points.
```

The separation is not merely a failure to find a good example.  In
characteristic zero,

```text
Hom_alg.grp(G_m,E)=0=Hom_alg.grp(E,G_m)                 (0.1)
```

for every elliptic curve `E`.  Thus an assignment

```text
2 |-> P_2,  3 |-> P_3 in E(Qbar)
```

can produce an SPD Neron--Tate matrix when `P_2,P_3` are independent, but it
is extra arbitrary data, not a functorial image of the two Kummer classes and
does not preserve their ordinary logarithms.

A Tate curve partially evades (0.1) only analytically and locally:

```text
K_v^*/q_v^Z  ~=  E_q(K_v),
phi_q^*(omega_E)=du/u.                                 (0.2)
```

Hence a local elliptic logarithm of `phi_q(u)` is `log_v(u)` modulo
`log_v(q)`.  But (0.2) is a rigid/analytic quotient, not an algebraic group
map `G_m -> E_q`; it is place-dependent and loses the chosen logarithm branch
modulo the Tate period.  Its local Neron function is not a quadratic form.

The audit therefore closes this route as a source of an already existing
rank-two SPD owner.  It leaves open only a genuinely new theorem that
constructs one global polarized 1-motive together with an exact, integral,
branch-aware return to the original Kummer owner.

```text
FUNCTORIAL_ALGEBRAIC_GM_TO_ELLIPTIC_BRIDGE: IMPOSSIBLE_NONTRIVIALLY
GENUS0_GENERALIZED_JACOBIAN_LOG_OWNER: YES
GENUS0_GENERALIZED_JACOBIAN_NERON_TATE_RANK: 0
TATE_UNIFORMIZATION_LOG_BRIDGE: LOCAL_ANALYTIC_MOD_PERIOD
SINGLE_TATE_PLACE_TROPICAL_GRAM_RANK: 1
GLOBAL_CANONICAL_RANK2_SPD_KUMMER_OWNER: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 1. The algebraic type obstruction

Let `f:G_m -> E` be a homomorphism of algebraic groups over a field of
characteristic zero.  As a rational map from `P1` to the proper curve `E`, it
extends over `0` and `infinity`.  If it were nonconstant, Riemann--Hurwitz
would give

```text
2g(P1)-2 = deg(f)(2g(E)-2) + R,
-2       = 0 + R,
```

with `R>=0`, a contradiction.  Thus `f` is constant, and a constant group
homomorphism is the identity map.  Conversely, a morphism from the proper
connected curve `E` to the affine group `G_m` is constant.  This proves
(0.1).

More generally, for a semiabelian extension

```text
1 -> T -> G -> A -> 0,                                (1.1)
```

the torus is a genuine subobject, but it does not inject into the abelian
quotient.  A Kummer point retained through `T -> G` remains in the weight
`-2` toric piece.  The positive Neron--Tate polarization lives on the proper
weight `-1` abelian quotient.  Projecting a toric Kummer label to that quotient
gives zero.

This is also visible in Cartier duality.  For a 1-motive `M=[L->G]`, the
Poincare biextension canonically pairs `M` with `M^vee`; it does not turn the
torus into an abelian subvariety.  The toric part is dual to a lattice.  A
positive self-pairing requires additional lattice data and a polarization,
not just the existing Neron--Tate form of `A`.

## 2. Minimal generalized-Jacobian example

Take

```text
X=P1,       D={0,1,infinity}.
```

For a reduced modulus with three rational points,

```text
0 -> G_m^2 -> J_D -> Jac(P1) -> 0,
Jac(P1)=0,
J_D ~= G_m^2.                                         (2.1)
```

After choosing one marked point as reference, the point `(2,3)` is a literal
point of this two-dimensional torus.  Pulling back the invariant forms
`dz_1/z_1,dz_2/z_2` along paths from `(1,1)` gives exactly

```text
(log_gamma(2),log_gamma(3)).                          (2.2)
```

Thus (2.1) is an honest rank-two *period owner*.  It is not an elliptic or
abelian height owner: the abelian Jacobian has dimension zero.  The canonical
dual pairing is between the torus and its character lattice.  On the direct
sum of the two sides its symmetric matrix is hyperbolic,

```text
H = [[0,I_2],[I_2,0]],       signature(H)=(2,2),       (2.3)
```

not positive definite.  Squaring (2.3) gives the identity, but that is the
same-owner Gram-square operation and has normalized gain exactly one.

The natural integral model is over `Z[1/6]`, because `(2,3)` is not a
`G_m^2`-section at `2` or `3`.  For the character `b=(m,n)`,

```text
alpha_b=2^m 3^n,
v_2(alpha_b)=m,
v_3(alpha_b)=n.                                       (2.4)
```

The bad-prime exponent matrix is `I_2`, hence saturated with determinant one.
At every `p>=5` both labels are units.  The global principal-value row obeys

```text
log|alpha_b|_infinity
 + log|alpha_b|_2 + log|alpha_b|_3 = 0.               (2.5)
```

Neron local pairings satisfy
`<D,div(f)>_v=log|f(D)|_v`; therefore global principal-divisor contributions
of this form cancel by (2.5).  They cannot be read as a positive global
quadratic form.

The ordinary toric height is positive but degree one:

```text
h(alpha^k)=|k| h(alpha),                               (2.6)
```

whereas Neron--Tate height is quadratic under multiplication.  Already

```text
h(6)+h(2/3)=log(6)+log(3)
           != 2log(2)+2log(3)=2h(2)+2h(3).            (2.7)
```

Thus polarization of the toric height does not manufacture a bilinear SPD
form.  Chambert-Loir's semiabelian construction reflects this exact weight:
for the degree-zero line bundle defining a `G_m` extension,
`[n]^*L ~= L^n`, not `L^(n^2)`.  Its relative height is a canonical
semiabelian height, but it is not the missing quadratic Neron--Tate metric on
the Kummer directions.

## 3. Tate-curve test

Let `K_v` be nonarchimedean and `0<|q|_v<1`.  Tate uniformization gives

```text
phi_q:K_v^*/q^Z -> E_q(K_v).                          (3.1)
```

For `0<=v(u)<v(q)`, the local Neron function is

```text
lambda(phi_q(u)) =
  (1/2) B_2(v(u)/v(q)) v(q),          0<v(u)<v(q),
  v(1-u)+(1/12)v(q),                  v(u)=0,          (3.2)

B_2(t)=t^2-t+1/6.
```

It is periodic under replacing `u` by `q^k u`, has singular intersection
terms, and is not a local quadratic form.  In fact local Neron functions grow
only logarithmically along multiples; the global quadratic height emerges
only after summing all places.

The lifted tropical quadratic term before quotienting has matrix

```text
Q_v = (1/v(q)) c_v c_v^T,
c_v=(v(2),v(3)).                                      (3.3)
```

It has rank at most one at every Tate place.  For the smallest transparent
tests, take valuation normalized by `v(p)=1`:

```text
v=2, q=2^5:  c_2=(1,0), Q_2=diag(1/5,0),
v=3, q=3^5:  c_3=(0,1), Q_3=diag(0,1/5).              (3.4)
```

Their formal sum is `(1/5)I_2`, but (3.4) belongs to two different local Tate
curves.  Adding the matrices silently replaces the requested single global
owner by a product of independently chosen local hosts.  Even if a global
elliptic curve has split multiplicative reduction at both places, there is no
algebraic map from `G_m^2` to that curve identifying its two global points
with the literal scalars `2,3`; one must separately choose global points and
prove all their local Tate parameters.

For (3.4), the discriminant and component costs are also explicit:

```text
ord_2(Delta(E_(2^5)))=5,   component order=5,
ord_3(Delta(E_(3^5)))=5,   component order=5.         (3.5)
```

In general the lifted coefficient is `1/N` while the multiplicative
discriminant exponent is `N`.  Increasing the degeneration length weakens
the putative Gram coefficient and increases the bad-reduction cost.  No
strict terminal surplus follows from degeneration.

The theta function of a Tate curve explains (3.2) and has simple zeros on
`q^Z`.  This is useful analytic structure, but it gives neither growing
theta multiplicity nor a branch-preserving Roy return.  Passing to the
quotient identifies `log_v(u)` modulo `log_v(q)`, precisely discarding the
period coordinate that the two-log Schanuel packet must retain.

## 4. Why choosing elliptic points is not a bridge

Let `E/K` have Mordell--Weil rank at least two and choose independent points
`P,Q`.  The matrix

```text
G_E(P,Q) = [[hhat(P),<P,Q>],[<P,Q>,hhat(Q)]]          (4.1)
```

is positive definite modulo torsion.  This is a genuine rank-two SPD owner.
But relabelling `P` as `2` and `Q` as `3` proves no compatibility with the
Kummer motive.  A valid bridge would require a functorial map of algebraic
groups or 1-motives carrying

```text
[Z^2 -> G_m^2], e_1 |-> 2, e_2 |-> 3
```

to the elliptic point motive while preserving the period row.  Its
semiabelian component would contain a nonzero map `G_m^2 -> E`, forbidden by
Section 1.  A mere lattice map `Z^2 -> E(K)` can choose `P,Q`, but the
commuting square kills the toric period map; it is exactly the arbitrary
replacement excluded by the same-object rule.

This also blocks the naive mixed-Shimura repair.  A polarized mixed Shimura
family can have a Tate boundary whose limiting torus carries ordinary
logarithms.  Moving into the interior supplies an abelian polarization only
after choosing a smoothing parameter and elliptic lifts.  The exact ordinary
logarithms survive only at the boundary (or modulo the Tate period), where
the abelian metric degenerates.  Such a degeneration may be a source of a
new limiting theorem, but it is not an existing exact SPD bridge.

## 5. Typed comparison

| Candidate | Preserves literal `log 2,log 3` | Canonical SPD rank 2 | One global algebraic owner | Result |
|---|---:|---:|---:|---|
| `J_(P1,D)=G_m^2` | yes | no | yes | toric period owner only |
| Poincare dual of toric 1-motive | yes | no, hyperbolic | yes | dual pairing only |
| arbitrary rank-two elliptic points | no | yes | yes | wrong labels |
| one local Tate curve | modulo `log q` | at most rank-one tropical term | local only | insufficient |
| two local Tate curves at 2 and 3 | separately | formal rank two | no | owner duplication |
| semiabelian extension | toric part yes | abelian part only | yes | weight separation |

## 6. Exact missing theorem

Any successful elliptic or semiabelian repair must prove a new result of the
following form.

```text
PolarizedKummerSemiabelianBridge(2,3)

Construct over one number field a polarized integral 1-motive H and a
commuting comparison from the literal Kummer 1-motive such that:

1. the Betti--de Rham period row is exactly the chosen log(2),log(3),
   including winding labels, not elliptic logs of arbitrarily chosen points;
2. the comparison has rank two after passing to the polarized owner;
3. the induced symmetric height matrix is canonical and positive definite;
4. all local terms at 2,3, discriminants, component groups and Tate periods
   are explicit and once-paid;
5. the comparison returns integrally to the original Kummer/Roy lattice;
6. the normalized minimum eigenvalue exceeds the complete attachment cost;
7. a multilevel theta construction gives actual growing multiplicity.
```

Standard generalized Jacobians, Poincare biextensions, Neron--Tate heights,
Tate uniformization and existing semiabelian canonical heights do not imply
these clauses.

## 7. Sources

Primary or authoritative sources used within their stated scope:

- P. Deligne / L. Barbieri-Viale and A. Rosenschon, 1-motives, Cartier
  duality and the Poincare biextension, *Deligne's conjecture on 1-motives*:
  https://archive.numdam.org/item/10.24033/msmf.400.pdf
- A. Chambert-Loir, *Geometrie d'Arakelov et hauteurs canoniques sur des
  varietes semi-abeliennes*, especially the relative-height construction and
  `[n]^*L=L^n` scaling:
  https://arxiv.org/abs/math/9805111
- B. Jordan, K. Ribet and A. Scholl, *Modular curves and Neron models of
  generalized Jacobians*, for the extension of the Jacobian by a torus:
  https://arxiv.org/abs/2207.13203
- J. Silverman, *The Arithmetic of Elliptic Curves*, Chapters VI and C.14,
  for Tate uniformization and local Neron functions:
  https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf
- B. Conrad, *Height Pairings*, Proposition 2.2 for the principal-divisor
  rule in local Neron pairings:
  https://math.stanford.edu/~conrad/BSDseminar/Notes/L16.pdf

## 8. Reproduction

Run

```text
python computations/check_t4_semiabelian_elliptic_kummer_height_bridge.py
```

The checker verifies the genus obstruction, generalized-Jacobian ranks,
hyperbolic signature, product formula, toric parallelogram failure, exact
Tate local values, rank-one tropical matrices and the artificial two-place
sum.

