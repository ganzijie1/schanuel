# MBIST endpoint edge class from pre-saturation mapping cones

## 0. Outcome

Comparing the `B+1` and `B` pre-saturation complexes does recover exactly the
information that the vertex quotient kills.  If

```
C_B = [N_B --> W_B]
```

is placed in homological degrees `1,0`, then the relative complex

```
R_B = Cone(C_(B+1) --> C_B)
```

has

```
H_1(R_B) isomorphic to W_(B+1)/N_(B+1),                 (0.1)
```

and its connecting map to `H_0(C_(B+1))` is the identity under this
identification.  Thus the next-layer class survives as a relative **edge
class**, even though its image in the `B` vertex group is zero.

This does not solve the marked control problem.  The natural map of adjacent
pairs induces the zero chain map

```
R_(B+1) --> R_B.                                      (0.2)
```

Consequently nonzero edge classes do not form a strict marked inverse system
under the existing inclusions.  Moreover, the cone canonically supplies a
relative group, not a distinguished element of that group.  An analytic
determinant scalar still does not provide `AN-M1`.

## 1. The pre-saturation complexes

Retain the actual fixed-`q` lattices

```
W_B = sum_(1<=k<=T) Delta^k P_B,
N_B = W_(B+1) + L_T D_der(P_B).                       (1.1)
```

The endpoint inclusion `P_(B+1) subset P_B` gives

```
W_(B+1) subset W_B,
N_(B+1) subset N_B,
W_(B+1) subset N_B.                                  (1.2)
```

The last containment is the endpoint term explicitly present in (1.1).
Define the injective two-term complex

```
C_B:       N_B --> W_B                               (1.3)
```

and use the inclusions in (1.2) as a chain map
`i_B:C_(B+1)-->C_B`.  Since both terms inject, one may represent the shifted
mapping cone by the quotient complex

```
R_B = C_B/C_(B+1)
    = [N_B/N_(B+1) --> W_B/W_(B+1)].                 (1.4)
```

This is the pre-saturation edge complex.

## 2. Relative edge theorem

### Theorem 2.1

Let `N' subset N subset W`, `N' subset W' subset W`, and assume
`W' subset N`.  For the inclusion

```
C'=[N'-->W'] --> C=[N-->W],                          (2.1)
```

put `R=C/C'`.  Then

```
H_1(R) = W'/N',                                      (2.2)
H_0(R) = W/N.                                        (2.3)
```

In the long exact sequence of the pair,

```
0 --> H_1(R) --partial--> H_0(C') --> H_0(C)
  --> H_0(R) --> 0,                                  (2.4)
```

the connecting map `partial` is the identity after identifying both its
source and target with `W'/N'`, the middle map `H_0(C')-->H_0(C)` is zero,
and `H_0(C)-->H_0(R)` is an isomorphism.

### Proof

A relative degree-one class is represented by `n in N` whose image in
`W/W'` is zero.  Hence

```
H_1(R)=(N intersect W')/N'=W'/N',                   (2.5)
```

using `W' subset N`.  Also

```
H_0(R)=W/(N+W')=W/N.                                 (2.6)
```

The cone boundary sends the class of `w in W'` in (2.5) to the same class
of `w` in `W'/N'`, proving the assertion about `partial`.  Exactness gives
the remaining statements.  QED.

### Interpretation

At the actual endpoint,

```
H_1(R_B) = W_(B+1)/N_(B+1)=H_0(C_(B+1)).             (2.7)
```

Thus the relative class is not a new copy invented after quotienting.  It is
the next raw vertex class reclassified as a boundary/edge class because the
entire next ambient lattice lies in `N_B`.

## 3. What Delta-saturation swallows

Put

```
Nbar_B=sum_(j>=0) Delta^j N_B,
Cbar_B=[Nbar_B-->W_B].                                (3.1)
```

The map `C_B-->Cbar_B` has relative complex concentrated in degree one,
with

```
H_1(Cbar_B/C_B)=Nbar_B/N_B.                          (3.2)
```

Its connecting map identifies this group with the kernel of saturation:

```
0 --> Nbar_B/N_B --> W_B/N_B --> W_B/Nbar_B --> 0.   (3.3)
```

Therefore an endpoint edge class represented at level `B+1` by
`w in W_(B+1)` survives repair if and only if

```
w notin Nbar_(B+1) modulo N_(B+1).                   (3.4)
```

Equivalently, its image in `W_(B+1)/Nbar_(B+1)` is nonzero.  In every audited
positive-residual family where the next repaired `p`-primary owner is zero,
all `p`-primary classes in (2.7) lie in the saturation kernel (3.2).  This is
the exact relative homology swallowed by `Nbar`.

## 4. Adjacent edge maps are zero

### Theorem 4.1 (natural edge-tower no-go)

For three nested pre-saturation complexes

```
C_(B+2) --> C_(B+1) --> C_B,                         (4.1)
```

the inclusions define a map of pairs

```
(C_(B+1),C_(B+2)) --> (C_B,C_(B+1)).                 (4.2)
```

The induced map

```
R_(B+1)=C_(B+1)/C_(B+2) --> C_B/C_(B+1)=R_B          (4.3)
```

is the zero chain map.  Hence it is zero on all relative homology groups.

### Proof

Every degree-zero element of `C_(B+1)` maps into the degree-zero subcomplex
being quotiented out in `R_B`; every degree-one element of `C_(B+1)` does the
same.  Both components of (4.3) are therefore zero.  QED.

### Corollary 4.2

Suppose `e_B in H_1(R_B)` is nonzero.  The natural adjacent-pair maps cannot
satisfy strict marked compatibility

```
e_(B+1) |--> e_B.                                    (4.4)
```

They send every class to zero.  Thus the relative construction alone fails
`AN-M4` for every nonzero marked edge tower.

This is stronger than failure of surjectivity after saturation: it happens
already for pre-saturation quotient cones.  Mapping cones retain an
individual killed class, but successive associated-graded pieces are not an
inverse system under the filtration inclusions.

## 5. Does the cone supply `AN-M1`?

The cone supplies the canonical module

```
H_1(R_B)=W_(B+1)/N_(B+1),                            (5.1)
```

and the canonical connecting isomorphism (2.7).  It does **not** supply a
canonical element of (5.1).  To define a marking map

```
eta_B:S_B-->H_1(R_B),                                (5.2)
```

one still needs an actual endpoint vector/cycle `w_B`, or dually a framed
functional plus a proved canonical lift.  A determinant section supplies
only determinant-line data and does not choose such a cycle.

The distinction is categorical: the connecting morphism in the exact
triangle is canonical, but a morphism between homology groups is not a
canonical nonzero element of either group.  For a universal counterexample,
let an edge group be `k^2` with a fixed volume form.  Every `SL_2(k)`
automorphism preserves the determinant data, while no nonzero vector is
fixed by all of `SL_2(k)`.  Hence there is no determinant-only functorial
rule selecting an edge cycle in general.

If the analytic construction independently gives compatible cycles `w_B`,
then (5.2) is a valid single-level `AN-M1` candidate.  But compatibility
cannot use the natural pair map (4.3), because it is zero.  A successful
replacement must provide new correspondences

```
tau_B:R_(B+1)-->R_B                                  (5.3)
```

not induced by the inclusions, and verify all of:

```
EDGE-C1  tau_B is a chain map preserving the integral lattices;
EDGE-C2  tau_B sends saturation kernels to saturation kernels;
EDGE-C3  H_1(tau_B)(e_(B+1))=e_B, not merely a unit multiple;
EDGE-C4  the marked annihilator and all higher Fitting ideals obey control;
EDGE-C5  the height/denominator cost is within the MBIST budget.            (5.4)
```

No current endpoint deletion, translation/Pascal map, or analytic determinant
section provides (5.3)--(5.4).

## 6. Finite prototype and counterexample

Let `p` be prime and use a basis `e_1,e_2,e_3` of `Z^3`:

```
W_0=<e_1,e_2,e_3>,  N_0=<p e_1,e_2,e_3>,
W_1=<e_2,e_3>,      N_1=<p e_2,e_3>,
W_2=<e_3>,          N_2=<p e_3>.                    (6.1)
```

Then `W_(j+1) subset N_j`, and every raw vertex group is `Z/p`.  The edge
groups are

```
H_1(C_0/C_1)=<e_2>/<p e_2> = Z/p,
H_1(C_1/C_2)=<e_3>/<p e_3> = Z/p.                    (6.2)
```

Both connecting maps are isomorphisms to the next vertex group, while the
natural map from the second edge complex to the first is zero in both chain
degrees.  Thus even a tower with nonzero, identically sized endpoint classes
does not give strict edge compatibility.

For saturation, take `N=pZ subset W=Z` and `Nbar=Z`.  The raw group `W/N` is
`Z/p`, the repaired group is zero, and

```
H_1([Nbar-->W]/[N-->W])=Nbar/N=Z/p                  (6.3)
```

is exactly the swallowed class.

## 7. Status

```
PRE_SATURATION_RELATIVE_EDGE_GROUP                 CONSTRUCTED
CONNECTING_CLASS_IDENTIFICATION                    PROVED
NBAR_SWALLOWED_KERNEL                              PROVED
NATURAL_ADJACENT_EDGE_TRANSITION                    ZERO
STRICT_NONZERO_MARKED_EDGE_SYSTEM_VIA_INCLUSIONS   IMPOSSIBLE
MAPPING_CONE_ALONE_SUPPLIES_AN_M1                   FALSE
DETERMINANT_ONLY_EDGE_CYCLE                         IMPOSSIBLE
MAPPING_CONE_INCLUSIONS_SUPPLY_AN_M4                FALSE
NEW_EDGE_CORRESPONDENCE_EDGE_C1_TO_C5               OPEN
UNIFORM_MBIST_EDGE_CLASS                            OPEN
SCHANUEL_PROVED                                     FALSE
```
