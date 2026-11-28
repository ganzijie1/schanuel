# Gamma double-arrow cylinder versus the diagonal Kummer envelope

Date: 2026-11-27

## 1. Verdict

The minimal primitive double arrow

```text
A:Q_0 direct-sum Q_1 ->
  Z e_(2,0,0) direct-sum Z e_(2,1,0),       A=I_2       (1.1)
```

cannot be promoted by its standard mapping cylinder to a filtered complex
quasi-isomorphic to

```text
E_(3,6)=M(3) direct-sum M(6),
M(a)=[Z -> G_m], 1 |-> a.                              (1.2)
```

The obstruction occurs before metrics or heights.  For the full `q=1`
Gamma boundary `d:Z^13->Z^15`, the cylinder boundary is

```text
d_Cyl=[d  A]
      [0 -I_2] : Z^15 -> Z^17.                        (1.3)
```

All fifteen Smith factors of (1.3) are one and its degree-zero homology has
rank two.  The mapping cone `[d A]:Z^15->Z^15` is unimodular and acyclic.
By contrast, the integral Hodge realization of (1.2) has rank four, with
weight-minus-two and weight-zero pieces both of rank two.  Therefore no
chain or filtered quasi-isomorphism can exist.

Putting the two production grades and two top colours on the `E_0` page of a
weight/Nygaard spectral sequence does not repair this: the `-I_2` cylinder
block kills the grade copy.  Matching two associated-graded labels before
this differential is not a comparison of the total objects.

```text
GAMMA_DOUBLE_ARROW_CYLINDER_H0_RANK: 2
GAMMA_DOUBLE_ARROW_CONE_H0_RANK: 0
KUMMER36_HODGE_REALIZATION_RANK: 4
FILTERED_QUASI_ISOMORPHISM_TO_KUMMER36: IMPOSSIBLE
CYLINDER_WEIGHT_ZERO_GRADE_SURVIVES: FALSE
KUMMER36_EXTENSION_CLASSES: (log(3),log(6)) mod 2piiZ
DOUBLE_ARROW_ENCODES_NODE_LABELS_3_6: FALSE
ASSOCIATED_GRADED_MATCH_SUFFICIENT: FALSE
MINIMUM_FEASIBLE_ENVELOPE_REQUIRES_NONCONTRACTIBLE_GRADE_CELLS: 2
GAMMA_KUMMER36_SAME_OBJECT: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. Exact cylinder calculation

The two columns of `A` are the literal top coordinates.  They are disjoint
from `im d`, and deleting the two top rows from `d` gives a unimodular
`13 x 13` matrix.  Hence `[d A]` is a unimodular `15 x 15` matrix.  This
proves both claims without rational homology:

```text
Cone(A):       H_1=0, H_0=0,
Cyl(A):        H_1=0, H_0=Z^2.                        (2.1)
```

The second identity is the usual cylinder deformation retraction onto the
old Gamma target.  A mapping cylinder packages a map and a homotopy; it does
not retain an additional copy of its domain in homology.

Suppose the top copy is assigned weight `-2` and the production-grade copy
weight `0`.  At quotient level the cylinder differential is

```text
x |-> (Ax,-x).                                         (2.2)
```

With the source copy at weight zero, the associated-graded weight-zero
differential is `-I_2`; the would-be `Gr_0^W` is contractible.  Assigning the
source a lower weight makes `-I_2` raise an increasing weight filtration and
is invalid.  Assigning it a higher weight merely moves the cancellation to a
later spectral-sequence differential.  The `E_infinity` object still has
rank two, not four.

This is the precise reason the double arrow cannot simultaneously be used as
a differential and retained as a Kummer weight-zero quotient.

## 3. The Kummer realization contains extension data

Deligne's construction gives, for each `M(a)`, an exact sequence

```text
0 -> H_1(G_m,Z) -> T_Z(M(a)) -> Z -> 0.                (3.1)
```

The torus line has weight `-2` and the lattice quotient weight `0`.  For
`E_(3,6)`, both have rank two.  In compatible Betti/de Rham bases the period
comparison has the schematic matrix

```text
P_(3,6)=
[2pii   0    log(3)    0   ]
[ 0    2pii    0      log(6)]
[ 0     0      1       0   ]
[ 0     0      0       1   ].                          (3.2)
```

Changing integral lifts changes `log(a)` by an integral multiple of `2pii`.
Because `log(3)` and `log(6)` are positive real numbers, neither extension
class is zero modulo `2pii Z`.

The double arrow (1.1) has only entries zero and one.  It is exactly the same
matrix if the node labels `{3,6}` are replaced by `{5,7}`.  It therefore
contains neither Kummer point, logarithm branch, extension class nor period
comparison.  An integral mapping cylinder cannot manufacture (3.2).

This uses the actual Hodge realization, not just a rank convention.  Deligne
defines `T_Z(M)` as the fibre product of `Lie(G)->G` with the lattice map and
identifies its weight filtration; see Section 10.1.3 of
https://www.numdam.org/item/PMIHES_1974__44__5_0/.

## 4. Nygaard does not change the cylinder result

One may label the two desired layers as Nygaard weights zero and one instead
of Hodge weights zero and minus two.  The homology calculation (2.1) is
unchanged.  The cylinder still kills one rank-two layer.

A genuine prismatic envelope additionally requires a p-adic formal object,
a prism ideal, semilinear Frobenius and Kummer classes for `3` and `6` at the
chosen place.  The raw Nygaard diagonal `(1,p)` is meaningful only after
those data exist.  Assigning the names `N^0,N^1` to the two cylinder blocks
does not create them.  Bhatt--Scholze's construction attaches Nygaard
filtration to prismatic cohomology of a specified geometric object, not to
an arbitrary filtered free complex; see https://arxiv.org/abs/1905.08229.

## 5. Minimum feasible replacement record

A rank-four comparison is possible only after replacing the cylinder by a
genuine enlargement.  At the chain level the minimum is

```text
C_enl=C^Gamma(1) direct-sum G_(3,6)[0],
G_(3,6)=Z g_3 direct-sum Z g_6,                        (5.1)
```

where the two new grade cells are **noncontractible**.  Then
`H_0(C_enl)=Z^4`.  The double arrow may be retained as a chosen splitting or
shear of this lattice, but not as a differential.

Even (5.1) gives only a split integral filtered lattice.  The minimum honest
record is:

```text
GammaKummerEnvelope36:
  chain_object          C_enl with two new noncontractible grade cells;
  weight_filtration     W_-2=top colours, Gr_0={g_3,g_6};
  node_dictionary       g_3->3, g_6->6, not grade->colour by notation;
  kummer_map            Z^2 -> G_m^2, (e_3,e_6)->(3,6);
  hodge_filtration      the two extension lines;
  period_comparison     the full matrix (3.2), including branch data;
  padic_realizations    Kummer/crystalline classes at every used place;
  prismatic_data        a geometric prism and semilinear Frobenius if
                        Nygaard weights are claimed;
  gamma_comparison      a full-chain primitive filtered map, not only Gr^W;
  roy_return            the same {3,6} rows and weighted T2 consumer.
```

After every field is supplied, the identity on the four declared bases would
be a filtered comparison by construction.  Presently only the old Gamma
complex and the abstract double arrow exist.  The two noncontractible cells,
node dictionary, Kummer extension and all comparison fields are new.

Thus (5.1) is the minimum feasible *shape*, not a constructed same-object
realization.  It also changes the endpoint homology from rank two to rank
four, so it must be charged as a new object rather than a harmless mapping-
cone stabilization.

## 6. Reproduction

Run:

```text
python computations/check_t4_gamma_cylinder_kummer36_nogo.py
```

The checker reconstructs the full `q=1` Gamma boundary, computes exact Smith
forms for its cone and cylinder, verifies the rank-four minimum enlargement,
and checks the period-extension obstruction.  The excluded Masullo
manuscript is not used, cited, or mined.
