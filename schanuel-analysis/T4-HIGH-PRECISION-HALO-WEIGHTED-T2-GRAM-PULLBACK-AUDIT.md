# T4 high-precision halo / weighted-T2 Gram pullback audit

Date: 2026-11-28

## 0. Verdict

The enlarged high-precision endpoint has a legal based algebraic model, but
the current artifacts do not determine its pullback from the growing
weighted-T2 metric.  Once the old and halo images in the T2 source are
written as `S_0` and `S_H`, the exact halo quotient Gram is

```text
Q_H=S_H^t G_T2 (I-P_0) S_H,                          (0.1)
P_0=S_0(S_0^t G_T2 S_0)^(-1)S_0^t G_T2.
```

Thus the missing datum is the cross pairing `S_0^t G_T2 S_H`, or
equivalently the weighted orthogonal projection of the halo away from the
old endpoint.  Ranks, labels, Smith invariants, the separate marginal
Grams, and even the total Gram determinant do not determine the graph
pullback.

There is a strict counterexample.  For every relative factorial `R`, rank
`m`, and arbitrarily large `K`, two positive rational weighted Grams have:

- identical based maps and relative graph `J=(R I,I)^t`;
- identical labels, ranks and Smith invariants;
- identical old and halo marginal Grams;
- identical total determinant and identical halo Schur complement;

but the normalized graph covolumes differ by the factor `K^m`.  Therefore
no theorem using only the presently emitted algebraic/Smith/marginal data
can bound the actual high-precision T4-to-T2 Gram ratio.

```text
NODE-UNFOLDED BASED HIGH-PRECISION ENDPOINT:          CONSTRUCTED
FORMAL S,T CHAIN/LABEL MAPS:                         CONSTRUCTIBLE
ACTUAL GROWING WEIGHTED G_T2 ON THOSE BASES:         NOT EMITTED
EXACT HALO SCHUR PULLBACK FORMULA:                    PROVED
SMITH/LABEL/RANK DATA DETERMINE GRAM RATIO:           FALSE
MARGINAL GRAMS PLUS TOTAL DETERMINANT SUFFICE:        FALSE
HALO SCHUR ALONE DETERMINES GRAPH PULLBACK:           FALSE
MINIMAL EXTRA DATUM:                                 CROSS PAIRING / PROJECTED HALO MAP
HIGH-PRECISION T4--WEIGHTED-T2 METRIC BRIDGE:        OPEN
```

## 1. The only legitimate based-map shape

For a fixed selected seed and node set, let

```text
E_hp=E_0 direct_sum H_hp
```

be the node-unfolded old-plus-`2r`-halo endpoint.  The algebraic transport
audit supplies standard bases, node projectors, and the relative graph

```text
J_rel=(R I,H)^t,       R=F_L/F_T.                    (1.1)
```

A weighted-T2 comparison needs based maps

```text
S:E_hp -> E_T2,
T:Y_hp -> Y_T2                                          (1.2)
```

such that the chain/evaluation and label diagrams commute.  In the notation
of the existing transport target, these are the literal identities

```text
T M_hp=D_T2 S,
T E_hp=E_T2,
lambda_T2 T=lambda_hp.                               (1.3)
```

The source flag must also be preserved:

```text
S(E_0) subset E_T2,0,                                (1.4)
```

where `E_T2,0` is the declared eliminated old subspace.  Otherwise the
block-shear Schur covariance theorem does not apply to the same quotient.

Write the based matrix of `S` by columns as

```text
S=[S_0 S_H].                                         (1.5)
```

If `G_T2` is the actual positive weighted Gram, the only legal endpoint
Gram is

```text
G_hp=S^t G_T2 S
    =[S_0^tG_T2S_0  S_0^tG_T2S_H;
      S_H^tG_T2S_0  S_H^tG_T2S_H].                  (1.6)
```

Declaring a Euclidean or diagonal halo metric independently of (1.6) is not
a pullback from weighted T2.

## 2. Exact halo Schur complement

Put

```text
G_00=S_0^tG_T2S_0,
C=S_0^tG_T2S_H,
G_HH=S_H^tG_T2S_H.
```

Schur complementation gives

```text
Q_H=G_HH-C^tG_00^(-1)C.                             (2.1)
```

Define the `G_T2`-orthogonal projector onto `im S_0` by

```text
P_0=S_0G_00^(-1)S_0^tG_T2.
```

Then (2.1) is exactly (0.1).  In words: the halo metric is the Gram of the
halo image after orthogonal projection away from the old image.  This is
the same canonical-correlation term that appears in the conditional Schur
audit.

If the induced integral quotient map is `D_H`, its correct normalized
determinant section is

```text
nu_H=sqrt(det(D_H^t Q_T2 D_H))/Delta(D_H).           (2.2)
```

For square `D_H`, the determinant and Smith factor cancel exactly, leaving
`sqrt(det Q_T2)`.  This is useful only after `D_H`, `Q_T2`, and their bases
come from the same map (1.2).  It does not estimate `det Q_T2`.

## 3. Same-everything algebraic counterexample

Fix integers `R>=1`, `m>=1`.  Let

```text
J=[R I_m; I_m]: Z^m -> Z^m direct_sum Z^m.           (3.1)
```

The bottom identity block makes `J` primitive:

```text
Delta_m(J)=1.                                        (3.2)
```

All coordinate labels and node projectors can be fixed once and for all.
Take a rational `0<t<1` and define two positive Grams

```text
G_+(t)=[R^(-2)I   tR^(-1)I; tR^(-1)I  I],
G_-(t)=[R^(-2)I  -tR^(-1)I;-tR^(-1)I  I].           (3.3)
```

Use the identity based maps `S=T=I`; all chain, label, rank and Smith data
are therefore identical.  The two metrics also have the same marginals:

```text
G_00=R^(-2)I,       G_HH=I.                          (3.4)
```

Their total determinants and halo Schur complements agree:

```text
det G_+(t)=det G_-(t)=R^(-2m)(1-t^2)^m,
Q_H,+ =Q_H,-=(1-t^2)I.                              (3.5)
```

Nevertheless the graph pullbacks are

```text
J^tG_+(t)J=2(1+t)I,
J^tG_-(t)J=2(1-t)I.                                 (3.6)
```

Choose

```text
t=(K^2-1)/(K^2+1),       K>=2.                      (3.7)
```

The ratio of normalized graph covolumes is then

```text
sqrt(det(J^tG_+J))/sqrt(det(J^tG_-J))=K^m.          (3.8)
```

It is arbitrarily large while every datum listed above, including the halo
Schur determinant, is unchanged.  The missing datum is the sign and action
of the cross pairing on the particular graph `J`, not merely its squared
canonical correlations.

There is a complementary no-go.  With the same maps, set

```text
G(a)=diag(R^(-2)I,a^2I),       a>0.                  (3.9)
```

Then `Q_H=a^2I`; its determinant may have arbitrary size while all integral
maps, labels, ranks and Smith factors stay fixed.  Thus algebraic cone data
alone do not even bound the halo Schur determinant.

## 4. Why existing block-shear covariance does not close this

The block-shear theorem says that once an actual flag-preserving map and
metric have been emitted, an upper triangular based change

```text
U=[A B;0 D]
```

transports the quotient Gram by `D^t Q_H D`; the shear `B` costs nothing in
the normalized determinant line.  This is an exact covariance statement.

The counterexample does not contradict it.  It shows that covariance cannot
choose between `G_+` and `G_-`, because they are two different weighted
metrics on the same based algebraic object.  The present high-precision
halo construction emits `J_rel` but not the actual growing weighted-T2
images `S_0,S_H` and their cross pairing.  There is therefore no metric to
which the covariance theorem can yet be applied.

Likewise, graph-triangularizing the clean/boundary rows over `Q` is not
enough.  The required source change must be integral or a controlled
isogeny, preserve (1.4), and transport the actual `G_T2`; otherwise it can
silently replace the correlation in (3.6).

## 5. Minimal additional structure

The smallest sufficient package is not a new rank theorem.  It is:

```text
WeightedHaloPullbackPackage:
  1. based, label-preserving chain maps S,T satisfying (1.3);
  2. a declared old/halo flag satisfying (1.4);
  3. the actual growing weighted Gram G_T2 in those same bases;
  4. the exact cross block C=S_0^tG_T2S_H, equivalently the projected
     halo map (I-P_0)S_H;
  5. the integral quotient map D_H and its determinantal divisor on that
     same projected plane;
  6. either an exact graph-triangular/isometric identity, or a quantitative
     lower and upper bound for the canonical correlations and det Q_H;
  7. an augmentation killing the free relative halo if the consumer still
     targets the old endpoint.
```

Items 1--5 make the expression well typed.  Item 6 is the missing estimate.
Item 7 is required for return to the old product-formula determinant line;
without it the enlarged endpoint is a genuinely new object.

A convenient exact sufficient condition is a flag-preserving based
isometry onto a weighted-T2 subcomplex:

```text
G_hp=S^tG_T2S,
S=[S_0 S_H],
(I-P_0)S_H=S_q D_H,                                  (5.1)
```

where `S_q` is an orthogonal based quotient frame whose Gram determinant is
already controlled.  Then (2.2) and block-shear covariance put the finite
index and Archimedean determinant on one normalized section.  No current
growing construction supplies (5.1).

## 6. Consequence

The halo/mapping-cone work has correctly solved algebraic legality,
incremental denominators, and selected-prime ownership.  It has not solved
the weighted metric comparison.  The sharp remaining target is no longer
"bound a condition number of some basis change", but:

```text
construct the actual projected weighted-T2 halo map (I-P_0)S_H on the
same labelled integral quotient, then bound its normalized determinant.
```

Any proof which specifies only the halo rank, its Smith factors, or the two
marginal Grams remains vulnerable to (3.3)--(3.8).

## 7. Reproduction

Run:

```powershell
python computations/check_t4_high_precision_halo_weighted_t2_gram_pullback.py
```

The checker uses constant-size exact rational matrices.  It verifies the
projected-halo Schur identity, all invariant data in the counterexample,
the arbitrary `K^m` graph-volume ratio, and arbitrary halo scaling.

## 8. Post-audit restricted resolution

The counterexample still rules out deriving cross terms from marginal data.
It is bypassed, not contradicted, by
`T4-SINGLE-PRIME-REPEATED-T2-LINE-WEIGHTED-HALO-BRIDGE-AUDIT.md`:
there the source is a direct sum of actual T2 exterior lines and the assembly
map itself emits the full Gram `q_* U_p^t U_p`.  Consequently the cross block
and projected determinant are computed rather than inferred.  The attachment
of the literal high-precision orbit to that restricted source remains open.
