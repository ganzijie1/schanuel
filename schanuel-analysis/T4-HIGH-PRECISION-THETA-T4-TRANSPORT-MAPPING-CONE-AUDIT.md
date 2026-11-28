# High-precision theta/T4 transport: based relative-cone audit

Date: 2026-11-28

## 0. Verdict

Fix an actual Roy-small seed `P` **after it has been selected**, and put

```text
nu=ord_0 P(z,e^z),       T=nu-2r+1,
L=nu+1=T+2r.                                             (0.1)
```

There is a concrete based, node-unfolded enlargement which contains every
precision-`L` row in the complete same-node coefficient-specialization
fibre and enlarges the boundary from `Poly_(<B)` to `Poly_(<B+2r)`.  It
preserves the label `p`, and for `p>L` its primitive saturation is a
`p`-unit, so the factors `p^(T-h)` and `p^T` survive.

The factorial comparison is much better than the raw `F_L^r` estimate.
Writing

```text
F_T=(T-1)!,       F_L=(L-1)!,
R=F_L/F_T=product_(n=T)^(T+2r-1)n,                    (0.2)
```

the low-degree block of the precision-`L` cleared logarithm table is
literally `R` times the precision-`T` cleared table.  Thus, **conditional on
retaining the old `F_T` lattice on the same based determinant line**, the
new clearing charge for `m` selected rows is only

```text
m log R=O(m r log(T+2r)).                              (0.3)
```

For `m=r=N^(3/5+o(1))`, this is
`N^(6/5+o(1))`, hence subcritical.

This does not make the transport complete.  The literal relative based map
has the form

```text
J_rel=(R I_m,H)^t : Z^m -> Z^m direct-sum H_unf,      (0.4)
```

where `H_unf` is the node-unfolded `2r`-cell halo.  Its projection to the
old rows has cokernel `(Z/RZ)^m`, while its full cone has free homology of
rank `rank H_unf`; it is not a `Cone(id)` and cannot disappear from the
determinant line.  The known old-row-span obstruction gives another
certificate: at one literal node, adjoining the high row raises rational
rank by one.

Therefore a based mapping cone constructs a legal **enlarged endpoint**, but
does not yet return it to the old Common--Roy product-formula endpoint.  A
second halo differential/augmentation would have to kill this free relative
homology while preserving the node labels, selected-prime factors,
primitive lattice and weighted metric.  No such differential is emitted by
the current production/four-face object.  Its shared production target also
folds the node grading, so the node-unfolded cone cannot be identified with
the actual endpoint by an identity map.

The metric obstruction is equally exact.  If `G` is the actual Gram on the
old-plus-halo target, the new charge is the normalized graph Gram and the
halo Schur complement, not a rank count.  The existing artifacts do not
supply this `G` as the pullback of the growing weighted T2 Gram.  Hence the
incremental denominator gate is improved and closed, while the old baseline
owner, relative free halo, fold comparison and Roy/T2 metric remain open.

```text
RELATIVE_FACTORIAL_RATIO_R:                         PROVED
INCREMENTAL_r_LOG_R_COST_IS_SUBCRITICAL:            PROVED
OLD_F_T_POWER_r_OWNER_REUSED_AUTOMATICALLY:         FALSE
NODE_UNFOLDED_RELATIVE_CONE_CONSTRUCTED:             PROVED
RELATIVE_CONE_IS_ACYCLIC:                           FALSE
HIGH_ROW_IN_COMPLETE_SAME_NODE_COEFFICIENT_FIBRE:   PROVED
HIGH_ROW_IN_OLD_SAME_NODE_ROW MODULE:               FALSE
SELECTED_p_POWER_SURVIVES_RELATIVE_PRIMITIVIZATION:  PROVED
NODE_FOLD_IS_A_CONTROLLED_IDENTITY:                  FALSE
BOUNDARY_EVALUATION_STACK_IS_JOINTLY_PRIMITIVE:      FALSE_IN_GENERAL
EXACT_ORDER_ADAPTIVE_QUANTIFIER_PRESERVED:           PROVED_PER_SEED
ROY_T2_HALO_SCHUR_METRIC_BOUND:                     OPEN
OLD_PRODUCT_FORMULA_RETURN:                         OPEN
HIGH_PRECISION_THETA_T4_TRANSPORT:                  PARTIAL_ENLARGED_OBJECT
SCHANUEL_PROVED:                                    FALSE
```

## 1. The relative factorial identity

For signed Stirling numbers of the first kind,

```text
u_i^(M)(X)=sum_(n=i)^(M-1) i! s(n,i) X^n/n!.         (1.1)
```

Since `L=T+2r`, one has

```text
u_i^(L)-u_i^(T)
 =sum_(n=T)^(L-1)i!s(n,i)X^n/n!.                     (1.2)
```

Let `C_M` be the matrix of all coefficients of `F_M u_i^(M)`, with
`F_M=(M-1)!`.  Then every entry is integral and, in degrees below `T`,

```text
C_L[:,0:T]=R C_T,       R=F_L/F_T.                   (1.3)
```

Thus the old cleared row embeds into the new cleared presentation with
diagonal block `R`.  Stirling gives

```text
log R=sum_(n=T)^(T+2r-1)log n
     =2r log T+O(r^2/T+r/T)                           (1.4)
```

when `r=o(T)`.  For `m=r`, (1.4) proves (0.3).

There is an essential lattice qualification.  In the original monomial
`Z`-lattice, `R(u_i^(L)-u_i^(T))` need not be integral.  The literal
integral halo is

```text
F_L(u_i^(L)-u_i^(T))=F_T R(u_i^(L)-u_i^(T)).          (1.5)
```

Therefore `R` is the incremental denominator only after the old
`F_T`-scaled lattice is retained.  It does not prove that `F_T^m` was
already paid on the high-rank endpoint.  Existing scalar old-precision
audits contain an `F_T` owner, while the current rank-`m` Common--Roy/T2
determinant line has no emitted based identity reusing all `m` copies.
Consequently the safe ledger is

```text
old baseline:       m log F_T, unless a same-line owner is supplied;
new increment:      m log R;                           (1.6)
```

and only the second line is newly proved subcritical.

## 2. Literal node-unfolded based cone

Let `I={p_1,...,p_m}` be the selected labels.  Before the production fold,
use standard based fibres

```text
C_unf=direct_sum_(p in I) Z^(A+1),
E_unf=direct_sum_(p in I) Poly_(<B+2r).               (2.1)
```

The raw rows `e_i R_(p+1)D^h` give the integral map into `C_unf`.  The
precision-`L` covector is a rational row on exactly the same `p` summand;
after the presentation (1.3)--(1.5), its relative graph is (0.4).  Here

```text
rank C_unf=m(A+1),       excess over m old lines=mA,
rank E_unf=m(B+2r),      boundary halo rank=2rm.       (2.2)
```

For the active choice `m=r`, these excess ranks have powers `9/5` and
`6/5`, respectively.  Rank is not automatically a height charge, but these
are the exact sizes of the blocks whose finite indices and metrics must be
cancelled or estimated.

The two-term relative complex is

```text
C_rel:  Z^m --J_rel--> Z^m direct-sum Z^(2rm).        (2.3)
```

Because the top block is `R I_m`, it is injective.  Its homology is

```text
H_1(C_rel)=0,
rank H_0(C_rel)=2rm.                                  (2.4)
```

Projection of (2.3) to the old line has torsion order `R^m`.  Formula
(2.4) is the concrete obstruction to calling the new cells common
contractible bulk.  The even simpler boundary inclusion

```text
Poly_(<B) -> Poly_(<B+2r)                             (2.5)
```

has Smith factors all one and free cokernel `Z^(2r)`.  Hence saturation
does not remove the halo.

The complete coefficient fibre is genuinely needed.  In the literal sample

```text
(A,B,T,L,p,h)=(3,1,3,5,7,1),                         (2.6)
```

the old same-node derivative rows have rank four, adjoining the high row
raises the rank to five, while the high row lies in the raw
coefficient-specialization fibre at derivative depth `h`.  Thus (2.1)
legally owns the row, but no based operation internal to the old row module
can produce it.

## 3. Label and selected-prime ownership

Every block of (2.3) is indexed by its original `p`; the raw coefficient
specialization, high covector, boundary tail and evaluation stay in that
summand.  Since

```text
p>L  implies  p does not divide R,                    (3.1)
```

the maximal-minor content `Delta_m(J_rel)` divides the visible top minor
`R^m` and is therefore a `p`-unit for every selected label prime.  Primitive
saturation of (2.3) cannot remove the row factors

```text
p^(T-h) on Lambda_T,       p^T on Lambda_(T+h).       (3.2)
```

Small-prime content of `J_rel` is not free; it is part of the relative Smith
ledger.  This distinction is enough for label ownership: the selected prime
survives, while primes at most `L` remain chargeable costs.

The actual production matrix has a shared coefficient target and folds
different node sources.  Folding `m` copies of a `2r`-halo to one shared
halo has

```text
rank kernel=2r(m-1).                                  (3.3)
```

Thus replacing the safe ranks in (2.2) by one shared `A+1` coefficient
fibre and one shared `2r` halo is not an identity comparison.  It requires
an explicit fold cone carrying this kernel, its primitive saturation,
constant line and metric.  The current four-face totalization supplies no
such controlled fold.

## 4. Boundary evaluation and primitive lattice

Even though each monomial evaluation row

```text
(1,p,p^2,...,p^(d-1))                                (4.1)
```

is primitive, a stack at nodes `p_1,...,p_m` need not be a primitive row
lattice.  For `d>=m`, its determinantal divisor is exactly

```text
Delta_m(V)=product_(i<j)|p_j-p_i|.                   (4.2)
```

Every maximal minor is an alternating polynomial and is divisible by the
Vandermonde; the first `m` monomial columns attain it.  For `(5,7,11)`, the
index is `48`, despite all three rows being primitive.

With selected primes in one interval and larger than the node differences,
no selected `p_i` divides (4.2), so the labelled large-prime owner again
survives.  Nevertheless both the finite saturation and Archimedean
Vandermonde charge remain:

```text
log Delta_m(V)<=binom(m,2) log(2P).                  (4.3)
```

For `m=r`, (4.3) is `N^(6/5+o(1))`, subcritical.  This controls only the
ordinary evaluation lattice, not the tail-polynomial matrix on the selected
Roy orbit; its additional maximal-minor content must be retained.

## 5. Height ledger

Let `P=max p_i`.  After, and only after, the old precision-`T` normalization
has a same-line owner, the incremental algebraic charges are:

| term | exact rank/upper logarithmic charge |
|---|---:|
| relative factorial | `m log R` |
| new node powers above degree `T-1` | at most `2mr log P` |
| Stirling halo coefficients | at most `m(A log(A+1)+O(log r))` before common-map costs |
| derivative orbit transition | `O(mr log(A+B))` |
| evaluation saturation/Vandermonde | at most `binom(m,2)log(2P)` |
| node-unfolded free halo | rank `2rm` |
| complete coefficient fibre excess | rank `mA` |

The coefficient estimate uses

```text
|i!s(n,i)|/n! <= i!,                                  (5.1)
```

and factors the already present `p^T` and old precision lattice before
counting the extra `2r` node degrees.  For `m=r`, `A=N^(6/5+o(1))`, and
`P=N^(3+o(1))`, every displayed **incremental** logarithmic term is at most
`N^(9/5+o(1))`, below the rank-`r` gain `N^(39/20+o(1))`.

This is not a closure ledger for two reasons.  First, the unresolved old
baseline `m log F_T` is critical at the first Cauchy collar and can be
supercritical when `nu` approaches the current `C_short` upper bound.
Second, (5.1) is a coefficient estimate in a normalized algebraic chart;
the actual quotient norm is the weighted T2/Roy metric charge in Section 6.

## 6. Exact metric charge

Write the actual positive Gram on the old line plus halo as

```text
G=[G_0  C; C^t G_H],
S_H=G_H-C^t G_0^(-1)C.                               (6.1)
```

Then

```text
det G=det G_0 det S_H.                               (6.2)
```

Thus enlarging the boundary pays the halo Schur determinant, not the
determinant of an arbitrarily chosen diagonal metric.  For the graph map
`J_rel`, the primitive relative image has normalized squared covolume

```text
det(J_rel^t G J_rel)/Delta_m(J_rel)^2.               (6.3)
```

Relative to the old metric its logarithmic charge is

```text
(1/2)log det(J_rel^t G J_rel)
 -log Delta_m(J_rel)-(1/2)log det G_0.                (6.4)
```

Equations (6.1)--(6.4) are invariant under the already audited
flag-preserving block shears, but they do not bound `S_H`.  Scaling the halo
metric changes (6.2)--(6.4) while leaving every rank, label, Smith factor and
`p`-power owner unchanged.  Therefore no algebraic cone calculation can
declare the metric cost subcritical.

To finish the transport, one must emit the growing weighted T2 source Gram
`G_T2`, based maps `S,T` to the enlarged T4 endpoint, and the identities

```text
T M_hp=D_T2 S,       T E=E_T2,
G_hp=S^t G_T2 S,     lambda_T2 T=lambda_hp.           (6.5)
```

No current artifact supplies (6.5) for the halo.

## 7. Exact-order quantifier and totalization boundary

The object key must include `(P,nu,T,L,I)`.  Precision `L=nu+1` is chosen
after reading the exact order of the selected short seed.  Rows at two
different values of `nu` are generically nonproportional.  Therefore a
fixed pre-seed T4 row cannot be silently reused.

For each fixed object key, nodewise Hasse prolongation and signed tensor
totalization with a fixed relation resolution are valid.  The direct sum
of (2.3) over nodes is a literal based construction and preserves all node
projectors.  What fails is the next step:

```text
node-unfolded high-precision totalization
  -> shared-target actual production/four-face endpoint
  -> old scalar Common--Roy product formula.          (7.1)
```

The first arrow needs the fold cone of (3.3); the second needs an
augmentation killing (2.4) and satisfying the metric diagram (6.5).
Neither follows from square-zero, equality of ranks, or abstract rational
invertibility.

Hence the precise status is:

1. the enlarged high-precision object is legal and based;
2. its incremental factorial ratio and selected-prime ownership are under
   control;
3. it defines a new determinant line with a genuine free halo;
4. return to the old product formula is still unproved.

## 8. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_high_precision_theta_t4_transport_mapping_cone.py
```

The checker verifies the exact `F_L/F_T` low-block identity, failure of `R`
to clear the halo in the original monomial lattice without the old `F_T`
owner, the literal same-node rank obstruction and complete-fibre ownership,
the free `2r` boundary cokernel, the node-unfolded relative graph and its
selected-prime-unit content, the nontrivial fold kernel, the exact
Vandermonde determinantal divisor, the halo Schur identity, and dependence
of the adaptive row on `nu`.
