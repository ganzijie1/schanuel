# Derived stabilization, relative cancellation, and Ext-direction audit

Date: 2026-11-26

## Verdict

There are two different questions, and the current data answer them
differently.

1. The **whole** literal-to-actual comparison is not a quasi-isomorphism.
   Adding contractible pairs, replacing it by a standard mapping cylinder, or
   applying an ordinary derived truncation which retains `H0` or `H1` cannot
   repair it.
2. A **matched quotient** may be compared without the whole map being a
   quasi-isomorphism.  The canonical exact sequence `0 -> K -> L -> P -> 0`
   and its degreewise integral labelled splittings are now emitted.  The
   relative comparison `P -> A_core` has `H0=(Z/3)^m` and no positive
   homology.  This is a valid controlled isogeny of the common consumer, not
   a contraction of the whole literal complex: the nonzero triangular
   coupling to `K` must be retained.

The exact triangular presentation

```text
0 -> K -> L -> P(phi) -> 0,
d_L = [ R_K     C_lower ]
      [  0        phi   ]
```

adds a second obstruction.  The block `C_lower:P_1 -> K_0` represents an
extension class in `Ext^1(P,K)`.  Contractible stabilization and mapping
cylinders do not reverse this class into `Ext^1(K,P)`.  A shift rotates the
distinguished triangle but changes degrees; a dual reverses the extension
only to one involving `K^vee,P^vee`, and changes both evaluation and the
determinant line.  No direction-reversal theorem follows from the present
data.

## 1. Exact `q=1` obstruction

Let `f:L -> A` be the rational chain comparison.  Direct exact computation
gives:

| face | `H0(L),H0(A),rank H0(f)` | `ker,coker H0(f)` | `H1(L),H1(A),rank H1(f)` | `ker,coker H1(f)` |
|---|---:|---:|---:|---:|
| B | `(3,2,2)` | `(1,0)` | `(19,62,2)` | `(17,60)` |
| R | `(7,3,3)` | `(4,0)` | `(17,62,2)` | `(15,60)` |

Consequently the rational homology of the whole cone is

```text
B: (H0,H1,H2) = (0,Q^61,Q^17),
R: (H0,H1,H2) = (0,Q^64,Q^15).
```

These dimensions are properties of the induced homology map, not of a
particular choice of bases.

## 2. Stabilization invariance theorem

Let `f:C -> D` be a morphism of bounded complexes in an additive category.

### Theorem 2.1

The following operations preserve whether `f` is a quasi-isomorphism.

1. Direct sum on either side with a contractible complex, together with any
   extension of `f` which is a homotopy equivalence on the new summands.
2. Replacement by the standard mapping-cylinder factorization
   `C -> Cyl(f) -> D`: the second map is a homotopy equivalence, and the first
   map is a quasi-isomorphism exactly when `f` is.
3. Elementary based expansions and collapses, because these are finite
   compositions of contractible stabilizations.

**Proof.** Contractible complexes have zero homology, so the kernels and
cokernels of every `H_i(f)` are unchanged.  The mapping cylinder deformation
retracts onto `D`; two-out-of-three gives the cylinder assertion.  Elementary
expansions are based models of the first operation.  Equivalently, all three
operations preserve the isomorphism class of `Cone(f)` in the derived
category.  `square`

Thus none of these operations removes the displayed `q=1` kernel or
cokernel.

### Derived truncation

A standard truncation can make `f` an isomorphism only on a range on which all
retained `H_i(f)` are already isomorphisms, with the usual edge condition.
Here `H0(f)` has kernel `1` or `4`, and `H1(f)` has large kernel and cokernel.
Hence no nonzero standard truncation retaining either group repairs the map.
Truncating away the entire cone, or passing to the Verdier quotient generated
by it, works tautologically but deletes the defect and its determinant and
evaluation data; it is not a stabilization of the same object.

## 3. Minimal homology-carrier repair over a field

For a linear map `F:V -> W`, choose

```text
V = ker(F) direct-sum V',
W = F(V') direct-sum coker(F).
```

Then the map

```text
V direct-sum coker(F) -> W direct-sum ker(F),
(k+v',c) |-> (F(v')+c,k)
```

is an isomorphism.  Conversely, if the old map is retained after projecting
away the new carriers, dimension counting shows that at least
`dim coker(F)` source carriers and `dim ker(F)` target carriers are necessary.

Applied degree by degree, the minimal rational carrier counts are:

| face | degree | add to source | add to target |
|---|---:|---:|---:|
| B | `H0` | `0` | `1` |
| B | `H1` | `60` | `17` |
| R | `H0` | `0` | `4` |
| R | `H1` | `60` | `15` |

This is a sufficient homology-level repair over `Q` after choosing
splittings.  It is not a chain-level integral repair supplied by the current
construction.  It adds genuine zero-differential homology, so it changes the
object and its determinant line.

## 4. Integral and determinant-line cost

Free zero-differential carriers cannot cancel finite integral homology.  For
clearance `3`, the exact `q=1` cone data are:

| face | free `(H0,H1,H2)` | `Tor H0` | `Tor H1` |
|---|---:|---|---|
| B | `(0,61,17)` | `(Z/3)^12` | `(Z/8)^2` |
| R | `(0,64,15)` | `(Z/3)^13` | `(Z/2)^5 + Z/4 + Z/8` |

With the convention

```text
tau(C) = product_i |Tor H_i(C)|^((-1)^i),
```

the torsion factor is `3^12/2^6` on B, `3^13/2^10` on R, and
`3^25/2^16` for both faces.  Reversing the determinant convention takes the
reciprocal; the prime valuations do not disappear.

An integral repair therefore needs Moore-type complexes or projective
resolutions for these torsion groups, plus maps realizing the actual
extension and Bockstein data.  Merely knowing the exponent `24` is
insufficient.  Such a repair necessarily records the above determinant
factor.  A based pair with differential `1` has canonically trivial
determinant contribution; a pair with differential `n` is not contractible
over `Z` and contributes `Z/n` homology and an `n`-factor.

## 5. Evaluation cost

The current raw functionals satisfy the strict comparison identity

```text
epsilon_A J0 = epsilon_L.
```

But they are not both rational chain augmentations.  At `q=1`,
`epsilon_A d_A` is nonzero and divisible by `3`, while
`epsilon_L d_L` is not identically divisible by `3`.  Evaluation modulo `3`
does descend from the **cleared cone**, because its degree-zero functional is
on the actual target and both blocks of `D1=[d_A,3J0]` are killed modulo
`3`.  This does not supply an augmentation of each separate complex.

Every carrier repair must therefore specify, rather than infer:

1. evaluation on every new homology carrier;
2. compatibility with the stabilized comparison;
3. whether the condition is over `Z`, `Q`, or only `F_3`;
4. primitivity of the resulting evaluation lattice.

Zero extension is valid only when all newly detected kernel directions lie
in the relevant evaluation kernel.  That condition is not a consequence of
the carrier dimensions.

## 6. Relative matched quotient and summand cancellation

The failure of the whole cone does **not** imply that no common bulk can be
cancelled.  The correct theorem is relative.

### Theorem 6.1 (based relative cancellation)

Suppose there are based direct-sum decompositions by subcomplexes

```text
L = M_L direct-sum E_L,
A = M_A direct-sum E_A
```

and, in these decompositions,

```text
f = [ u  a ]
    [ 0  g ].
```

If `u:M_L -> M_A` is a based integral chain isomorphism, then the integral
source shear

```text
(m,e) |-> (m-u^{-1}a(e),e)
```

changes `f` to `diag(u,g)`.  Hence

```text
Cone(f) = Cone(u) direct-sum Cone(g)
```

up to a based chain isomorphism, `Cone(u)` contracts, and the full defect
`Cone(g)` is retained.  The whole map `f` need not be a quasi-isomorphism.

For cancellation in the evaluated integral category one additionally needs:

- chain idempotents defining the two direct summands;
- integral `u^{-1}` and integral shear, so the lattice index is one;
- evaluation compatibility of the shear;
- an explicit statement that every extra/tail generator belongs to the
  retained `E` complex;
- determinant and metric norm one for the chosen contraction, or an explicit
  cost ledger when they are not one.

If `u` is only rationally invertible, the theorem gives rational
cancellation.  Its denominator and `Cone(u)` torsion must remain in the
integral ledger.  It cannot be called a based integral cancellation.

### The canonical quotient now available

The separate matched-core construction has now emitted integral labelled maps

```text
0 -> K -> L -> P -> 0
```

which are split in each degree.  If `s1,s0` are the canonical label sections,
the failure of those sections to form a chain splitting is exactly

```text
C_lower = (I-s0 J0) d_L s1 : P1 -> K0.
```

At `q=1`, its rank is `5` on B and `8` on R.  Thus the quotient is canonical,
but `L` is a triangular extension rather than the direct sum required by
Theorem 6.1.  This distinction is essential: the degreewise projectors exist,
while chain projectors splitting off `P` do not follow because `C_lower` is
nonzero.

The quotient core and actual consumer core are

```text
P:       Z^n --phi-->  Z^m,
A_core:  Z^n --3phi--> Z^m.
```

They are chain-isomorphic over `Q`.  The chain-compatible integral comparison
`F1=I,F0=3I` has

```text
H_i(Cone F)=0 for i>0,
H0(Cone F)=(Z/3)^m,
m=12 on B and m=13 on halo-preserving R at q=1.
```

Therefore the **relative matched quotient is now feasible**.  Its exact
integral price is order `3^m`, not one cyclic factor.  The quotient preserves
the target labels and evaluation; the actual coordinate core also preserves
the full integral degree-zero boundary lattice.  Positive actual homology and
the kernel extension remain outside this consumer theorem.

### Why a coordinate subcomplex was not enough

At `q=1`, a naive coordinate common-label subcomplex already fails:

| face | literal target rows killed by `J0` | individual source columns with no such tail | rational combinations with no tail | rank after `J1` |
|---|---:|---:|---:|---:|
| B | `6` | `0` | `29` | `12` |
| R | `11` | `4` | `26` | `11` |

Thus common labels alone did not define a direct **subcomplex**.  The canonical
quotient resolves this ambiguity without deleting the tails: they form `K`,
and the displayed `C_lower` records their interaction with `P`.

There is also an integral mismatch: unscaled `J0` has unit coordinate pivots
but `J1` has denominator `3`; after clearing, `3J0` has pivots `3`, not units.
Therefore the emitted cleared comparison is not the unit `u` of Theorem 6.1;
it is precisely the controlled relative isogeny with cone `(Z/3)^m`.

## 7. The triangular Ext-direction obstruction

For the displayed exact sequence write, in arbitrary degrees,

```text
D = [ d_K  C ]
    [  0  d_P].
```

The square-zero equation says that `C` is a cocycle in the Hom complex.  Its
class is the Yoneda/derived extension class

```text
[C] in Ext^1(P,K).
```

Change the chosen labelled splitting by shears `H0,H1`.  Direct block
multiplication gives

```text
C |-> C + d_K H1 - H0 d_P.                 (7.1)
```

Hence the lower attachment can be removed by a filtered chain isomorphism
exactly when `[C]=0`; over `Z`, equation (7.1) must have an integral solution.
If the target evaluation is `(epsilon_K,epsilon_P)`, the same shear changes

```text
epsilon_P |-> epsilon_P + epsilon_K H0.
```

So splitting in the evaluated category requires the stronger relative
condition `epsilon_K H0=0` (or an explicitly accepted change of evaluation).

An attachment in the opposite direction represents a class in
`Ext^1(K,P)`, a different group.  The following operations do not supply a
canonical map between these groups:

| operation | effect on the extension |
|---|---|
| contractible/elementary stabilization | changes representatives by Hom-complex coboundaries; preserves `[C]` |
| mapping cylinder | replaces the same derived morphism by a homotopy-equivalent model |
| shift/triangle rotation | moves the connecting morphism and changes degrees/heart; it is not an opposite short exact sequence of the same complexes |
| dual | gives a reversed extension of `K^vee` by `P^vee`; needs chosen self-dualities to return to `K,P` |
| truncation | may discard the class only by discarding the degrees carrying it |

Dualization also sends the determinant line to its dual and turns an
evaluation functional into dual/co-evaluation data.  To use it here one would
need explicit integral perfect pairings

```text
K ~= K^vee,  P ~= P^vee
```

that are compatible with labels, evaluation, metric, and primitive lattices,
and then prove that the dual class maps to the requested opposite coupling.
No such pairings are currently emitted.

There is also a precise variance condition for transporting the existing
extension through the new relative core.  Let

```text
F:P -> A_core,              alpha=[C_lower] in Ext^1(P,K).
```

Since `Ext^1(-,K)` is contravariant in its first argument, an extension of
`A_core` by `K` compatible with the old one exists only if there is

```text
beta in Ext^1(A_core,K)  with  F^*(beta)=alpha.       (7.2)
```

Thus this operation is an Ext-descent/lifting problem along `F`, not an
automatic pushout.  In the triangle `P -> A_core -> T -> P[1]`, with
`T=H0(Cone F)=(Z/3)^m`, the connecting map into `Ext^2(T,K)` is the exact
obstruction to (7.2); when a lift exists its ambiguity is controlled by the
adjacent `Ext^1(T,K)` term.  The same statement must be made in the augmented
category to preserve evaluation.

Even a solution of (7.2) still has the old orientation: it lies in
`Ext^1(A_core,K)`.  The requested reverse attachment lies in
`Ext^1(K,A_core)` and requires a separately constructed class or a proved
duality identifying these two particular Ext groups and classes.

Therefore mapping cylinders, shifts, duals, and elementary stabilizations do
not by themselves convert `C_lower:P_1 -> K_0` into the requested
extension-source-to-raw-target coupling.  The minimal valid exits are:

1. prove `[C_lower]=0` in the **integral evaluated** Hom complex and split it;
2. solve the consumer-compatible Ext lifting condition (7.2), then construct
   the reverse `Ext^1(K,A_core)` class separately and prove its evaluation;
3. supply a compatible integral duality identifying the two Ext groups and
   the particular classes.

## 8. Checker

Run

```text
python computations/t4_derived_stabilization_nogo.py
```

It reconstructs the `q=1` B/R maps, computes every displayed rational
kernel/cokernel, imports the exact integral Smith calculation and canonical
matched quotient, verifies the minimal carrier isomorphisms and the
`(Z/3)^m` relative cone, tests the coordinate relative-core condition, and
symbolically checks formula (7.1) and the induced evaluation change.  It emits
`T4_DERIVED_STABILIZATION_NOGO=PASS`.  No all-window extrapolation is claimed.
