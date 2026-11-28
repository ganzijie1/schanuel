# Adapted HN flags from a minimum 2-adic basis: a sufficient condition and an actual obstruction

Date: 2026-11-28

## 0. Verdict

Let `J:Z^D -> Z^T` have rank `T`, let `K=ker_Z J`, and choose a
`v_2(det)`-minimum column basis `B`.  For every nonbasis element `e`, let
`q_e` be its primitive fundamental circuit.  The minimum-basis theorem gives

```text
q_e[e] odd,
q_f[e]=0 for f!=e.                                   (0.1)
```

This has two consequences stronger than mod-two independence.

1. The packet span `L=<q_e>` has odd index in `K`, so
   `L/16L -> K/16K` is an isomorphism.  Every exact mod-16 class, including a
   marked class if it exists, is retained.
2. The nonbasis coordinate projection is an automatically bounded inverse
   for the rational packet basis.  If

   ```text
   M=max_e ||q_e||_infinity,   d=D-T,                (0.2)
   ```

   then for `Q(a)=sum_e a_e q_e`,

   ```text
   ||a||_infinity <= ||Q(a)||_infinity
                   <=d M ||a||_infinity.            (0.3)
   ```

Thus the following is a positive, checkable sufficient condition.

```text
ShortMinimumBasisFlag:
  B is v_2-minimum;
  log(d M)<=N^(1+o(1));
  and, for an adelically saturated HN flag,
  log [K:L]<=N^(1+o(1)).                             (0.4)
```

Under (0.4), every exact marked mod-16 class has a representative of
coefficient height `exp(N^(1+o(1)))`.  The saturated coordinate flag has
one-step comparison cost at most `log(dM)+2log[K:L]`, hence the same power
bound.  This is a sufficient condition, not a theorem that the active
exponential jets satisfy it.

The actual clustered-node circuit from the hereditary-tau audit proves that
minimum 2-adic selection alone cannot imply (0.4).  On that literal
restriction of `J_T`, the kernel has rank one, so there is no ordering or
alternative fundamental-circuit flag.  Its primitive circuit contains a
coordinate divisible by

```text
2^[q(T-A-1)].                                        (0.5)
```

At the active scales this gives

```text
log M=Omega(N^(27/20)),                              (0.6)
```

far above the coefficient-height allowance `N^(1+o(1))`.  Therefore a
minimum basis does not automatically avoid the critical clustered-node bad
circuits, and no ordering repairs the rank-one obstruction.

A consecutive, balanced node profile has much smaller top-deletion potentials
on the analytic `N^(27/20)` scale.  It nevertheless still fails the stricter
coefficient-height budget: the ratio of a central and endpoint top cofactor
is `binom(m-1,floor((m-1)/2))^r=exp(Theta(T))`.  Primitive normalization does
not change a coordinate ratio.  Thus a useful global flag must balance the
Archimedean and 2-adic potentials simultaneously; uniform consecutive loads
do not suffice.

```text
MINIMUM_BASIS_PACKET_PRESERVES_MOD16:               PROVED
FUNDAMENTAL_PACKET_BOUNDED_RATIONAL_INVERSE:        PROVED
SHORT_MINIMUM_BASIS_FLAG_SUFFICIENT:                PROVED
MINIMUM_2ADIC_BASIS_ALONE_CONTROLS_HEIGHT:          FALSE
NODE_ORDERING_REPAIRS_RANK_ONE_CLUSTER_CIRCUIT:     FALSE
CONSECUTIVE_BALANCED_TOP_POTENTIAL_SUBCRITICAL:     PROVED
CONSECUTIVE_BALANCED_COEFFICIENT_SHORT:             FALSE
ACTIVE_FULL_PRIMITIVE_CIRCUIT_CONTENT_BOUND:        OPEN
ACTIVE_ADELIC_EQUILIBRIUM_PROFILE:                  OPEN
ACTIVE_ADAPTED_HN_FLAG:                             OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The packet preserves mod 16, not merely mod 2

The minimum-basis circuit theorem proves that `I=[K:L]` is odd.  Multiplying
by `16` is an automorphism of the finite group `K/L`, hence the exact sequence

```text
0 -> L -> K -> K/L -> 0                             (1.1)
```

gives

```text
L/16L = K/16K.                                      (1.2)
```

Both groups inject into the ambient coefficient space modulo `16`, because
`K` is saturated in `Z^D`.  Therefore every residue of an exact integral jet
relation is represented by a combination of the `q_e`.

More explicitly, let `u_e=q_e[e]`.  Given `x in K`, choose

```text
a_e = x[e] u_e^(-1) mod 16.                         (1.3)
```

Then `x-sum a_e q_e` has all nonbasis coordinates divisible by `16`.
Dividing this difference by `16` in the ambient lattice remains in `K`, so
(1.3) proves the required congruence.  Representatives may be chosen with
`|a_e|<=8`.

It follows that, whenever the separate Bockstein/parity-transversality gate
has supplied a marked class `g in K/16K`, the packet contains a representative
`P_g` satisfying

```text
||P_g||_infinity <=8 d M.                            (1.4)
```

The minimum-basis theorem preserves a marked class; it does not prove that
the class exists.

## 2. A bounded inverse is already built into the packet

Order the nonbasis elements as `e_1,...,e_d`.  Since a fundamental circuit
for `e_s` is supported on `B union {e_s}`, its nonbasis block is diagonal:

```text
q_(e_s)[e_t]=u_s delta_(s,t),     u_s odd.           (2.1)
```

For any real coefficient vector `a`, the `e_s` coordinate of `Q(a)` is
`a_su_s`.  Since every nonzero odd integer has absolute value at least one,

```text
||a||_infinity<=||Q(a)||_infinity.                  (2.2)
```

The triangle inequality gives the other half of (0.3).  Hence the packet is
not merely linearly independent: its inverse coordinate map has norm at most
one in the coefficient sup norm.  All archimedean concentration is confined
to the forward norm `dM`.

Let

```text
F_s=span_Q(q_(e_1),...,q_(e_s)) intersect K.         (2.3)
```

This is a saturated integral flag.  Put
`L_s=<q_(e_1),...,q_(e_s)>`.  The natural map

```text
F_s/L_s -> K/L                                             (2.4)
```

is injective: `F_s intersect L=L_s`, because the packet is a rational basis
and an element of `F_s` has zero coefficients in all later packet directions.
Thus `[F_s:L_s]<=I=[K:L]` for every `s`.  Comparing two consecutive saturated
layers can use both adjacent indices, so its finite-place correction is at
most `2log I`; (0.3) bounds the archimedean comparison by `log(dM)`.  This
proves the sufficient condition (0.4) for every ordering of the packet.

For the active exact-kernel Taylor argument, the coefficient-height target is

```text
log height <=N^(1+o(1)).                            (2.5)
```

This is stronger than merely asking for `o(N^(27/20))`; it ensures that the
same exact polynomial remains inside the coefficient body from which the Roy
halo follows.

## 3. The actual rank-one obstruction to minimum-basis flags

Use the actual exponential-jet columns on nodes

```text
x_*=1,        x_a=2^q a, 1<=a<=m,                   (3.1)
```

with loads

```text
rho_*=1,
1<=rho_a<=A+1,
sum_a rho_a=T.                                      (3.2)
```

The first `T` rows on these `T+1` columns form a rank-`T` restriction `C`.
Let `c_x` be the cofactor obtained by deleting the top column at node `x`.
The confluent determinant formula gives

```text
v_2(c_*)-v_2(c_a)>=q(T-A-1).                        (3.3)
```

Let `g` be the gcd of all `T+1` cofactors.  Since

```text
v_2(g)<=min_a v_2(c_a),                             (3.4)
```

the coordinate of the primitive circuit `q_C=c/g` at the odd-node top
column satisfies

```text
v_2(q_C[*])>=q(T-A-1),
||q_C||_infinity>=2^[q(T-A-1)].                     (3.5)
```

A minimum-valuation basis of this restriction deletes a cofactor attaining
`v_2(g)`.  Its only nonbasis fundamental circuit is `q_C` itself.  Thus
(3.5) applies to every minimum-basis packet on the restriction.  The kernel
rank is one, so reordering, triangular packet reduction, or choosing another
HN coordinate flag cannot change it.

With

```text
m=ceil(T/(A+1)),
q=floor(log_2(B/(2m))),                              (3.6)
```

the active schedule gives

```text
q=(9/20+o(1))log_2 N,
log ||q_C||_infinity>=Omega(N^(27/20)).              (3.7)
```

This proves that `v_2`-minimality plus odd pivots cannot imply a useful
Roy-height bound, even within the actual exponential-jet family.  It also
shows that `ShortMinimumBasisFlag` is not hereditary under arbitrary column
restrictions.

The argument does not prove that every global minimum basis of the full
active rectangle contains this circuit as a fundamental circuit.  Hence a
carefully selected global flag remains possible, but it must be proved to
avoid the bad restrictions rather than inherit safety from minimum-basis
optimality.

## 4. Consecutive balanced nodes remove one defect but remain too tall

There is a concrete positive indication for node ordering.  Take consecutive
nodes

```text
0,1,...,m-1                                          (4.1)
```

with a common load `r`.  For the cofactor deleting the top derivative at
node `j`, the removed 2-adic potential is

```text
L_2(j)=v_2((r-1)!)+r[v_2(j!)+v_2((m-1-j)!)].        (4.2)
```

Legendre's formula gives

```text
L_2(j)=v_2((r-1)!)+r[m-1-s_2(j)-s_2(m-1-j)].        (4.3)
```

Therefore

```text
osc_j L_2(j)<=2r ceil(log_2 m).                     (4.4)
```

The corresponding archimedean logarithmic potential is

```text
L_infinity(j)=log((r-1)!)+r log(j!(m-1-j)!),        (4.5)
```

and hence

```text
osc_j L_infinity(j)
 <=r log binom(m-1,floor((m-1)/2))
 <=r(m-1)log 2=O(T).                                (4.6)
```

At active depth, `T=Theta(N^(27/20)/log N)`, so (4.6) is
`o(N^(27/20))`; (4.4) is smaller still when `m` grows.  Thus consecutive
balanced ordering eliminates the clustered-node critical gap for all top
deletions on the analytic scale.

It does **not** meet the coefficient budget.  Let `c_j` be the top-deletion
cofactor at node `j`.  Formula (4.5) gives the exact ratio

```text
|c_floor((m-1)/2)| / |c_0|
 =binom(m-1,floor((m-1)/2))^r.                      (4.7)
```

The ratio is unchanged after division by the gcd of all cofactors.  Since a
nonzero primitive coordinate has absolute value at least one,

```text
log M >=r log binom(m-1,floor((m-1)/2))
       =Theta(rm)=Theta(T).                          (4.8)
```

For the active `T`, this has power `27/20`, not the allowed coefficient power
`1`.  Internal-deletion content cannot repair a ratio of two already present
coordinates.  Hence equal loads on consecutive nodes are ruled out as a
`ShortMinimumBasisFlag` supplier.

The corrected structural target is an **adelic equilibrium profile**: choose
node loads and a global minimum basis so that the real logarithmic potential,
the 2-adic potential, the factorial load, and the primitive cofactor content
are simultaneously flat to `N^(1+o(1))`, while retaining the odd-pivot packet.
No such active profile is constructed here.

## 5. Exact finite evidence

The checker verifies two actual jet restrictions with the same loads.

```text
nodes (0,1,2,3):   primitive circuit norm 702,
                   full cofactor v_2 range 2;
nodes (1,8,16,24): primitive circuit norm 60095246400,
                   full cofactor v_2 range 25.       (5.1)
```

For the clustered instance the minimum cofactor positions are internal
columns.  Nevertheless the primitive odd-node top coordinate is `2^25`,
which is even stronger than the top-only lower bound.  The checker also
constructs a minimum-basis fundamental-circuit packet for the actual
`(A,B,T)=(2,2,5)` jet matrix and verifies the diagonal odd pivots, the
two-sided norm inequality (0.3), and exact recovery of packet residues
modulo `16`.

Run:

```powershell
python computations/check_t4_adapted_hn_flag_minimum_basis_circuit.py
```
