# Roy--literal T4--T2 determinant metric block-shear audit

Date: 2026-11-28

## 0. Verdict

There is an exact determinant-line bridge for every **already emitted**
same-object based reduction.  It is stronger than a condition-number bound
and weaker than an isometry of the full source norm.

Let a positive Gram be written relative to an eliminated subspace and its
declared quotient as

```text
G=[G_00 G_0q; G_q0 G_qq],
S_G=G_qq-G_q0 G_00^(-1) G_0q.
```

If a based change preserves the eliminated subspace,

```text
U=[A B; 0 D],
G'=U^T G U,
```

then its quotient Schur Gram is exactly

```text
S_(G')=D^T S_G D.                                    (0.1)
```

The blocks `A` and `B`, including an arbitrarily large shear `B`, disappear
from the quotient formula.  For an integral full-rank quotient map `D`, put

```text
nu(D,S_G)=sqrt(det(D^T S_G D))/Delta_q(D),           (0.2)
```

where `Delta_q(D)` is the maximal determinantal divisor.  When `D` is
square, `Delta_q(D)=|det D|`, so

```text
nu(D,S_G)=sqrt(det S_G).                             (0.3)
```

Thus the finite Smith index and the Archimedean quotient determinant are
the two coordinates of one normalized determinant section.  They must be
charged once, not separately.

The actual two-node `B=5` comparison realizes this cancellation on its
unlabelled rank-two plane.  Its top shear has determinant one and its bottom
comparison has determinant 24.  For every positive bottom Gram `H`,

```text
sqrt(det(B^T H B))/Delta_2(B)=sqrt(det H).           (0.4)
```

This removes a possible duplicate `log 24` in a same-object determinant
ledger.  It does **not** construct the missing labelled Roy--T2 map or the
global weighted T2 Gram.  In particular, it does not permit replacing the
literal transported Schur metric by an independently declared T2 metric.

```text
BLOCK_TRIANGULAR_SCHUR_COVARIANCE:                  PROVED
SCHUR_SMITH_NORMALIZED_VOLUME_INVARIANCE:           PROVED
LITERAL_T4_SPLIT_WITH_TRANSPORTED_SCHUR_METRIC:     ACTUAL
B5_TOP_DETERMINANT_DISTORTION:                      ZERO, ACTUAL
B5_BOTTOM_INDEX_GRAM_ONCE_PAYMENT:                  PROVED, ACTUAL
B5_OLD_LABEL_DICTIONARY_COMPARISON:                 NOT CONSTRUCTED
B5_REWRITTEN_EXTENSION_LABEL_DIAGRAM:               CONSTRUCTED_FIXED_PACKET
GLOBAL_ROY_TO_WEIGHTED_T2_BASED_MAP_AND_GRAM:       OPEN
VECTOR_LEVEL_CONDITION_NUMBER_CONTROL:              OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Block Schur covariance

Let `E=E_0 direct_sum E_q`, with `G_00` positive definite.  The quotient
metric on `E/E_0` is the minimum-energy metric

```text
S_G=G_qq-G_q0 G_00^(-1) G_0q.                       (1.1)
```

Take a change of coordinates preserving `E_0`,

```text
U=[A B; 0 D],       A,D invertible.                  (1.2)
```

The induced map on `E/E_0` is `D`; `B` changes a representative only by an
element of `E_0`.  Minimizing first in the `E_0` coordinate proves (0.1).
Equivalently, direct block multiplication and Schur elimination give

```text
det(U^T G U)
 =det(A)^2 det(G_00) det(D)^2 det(S_G),              (1.3)
det((U^T G U)_00)=det(A)^2 det(G_00),                (1.4)
```

and division gives

```text
det S_(G')=det(D)^2 det S_G.                         (1.5)
```

The matrix identity (0.1), not only its determinant, is checked exactly.
It is important that `U` preserve the eliminated subspace.  If the lower-left
block is nonzero, the declared quotient flag changes, and neither (0.1) nor
(1.5) is valid for the old quotient in general.

## 2. The one-charge Schur--Smith invariant

For an injective integral map `F:Z^q -> Lambda` into a metrized lattice
plane with Gram `H`, its image has raw covolume

```text
sqrt(det(F^T H F)).                                  (2.1)
```

Its saturation index is the maximal determinantal divisor
`Delta_q(F)`.  Hence the covolume of the primitive saturated determinant
line is

```text
nu(F,H)=sqrt(det(F^T H F))/Delta_q(F).               (2.2)
```

For a square full-rank integral `D`,

```text
det(D^T H D)=det(D)^2 det H,
Delta_q(D)=|det D|,                                  (2.3)
```

which proves (0.3).  Combining (0.1) and (2.3) gives the exact quotient
version

```text
sqrt(det S_(G'))/Delta_q(D)=sqrt(det S_G).           (2.4)
```

This is the requested block-determinant identity joining the finite Smith
divisor and the Archimedean Gram.  It applies only when both are computed
from the same `D`, the same rational plane, and the transported metric.
Using a Smith divisor from one map and a Gram from another is not (2.4).

For a rational `D`, choose the least positive `m` with `mD` integral and
apply (2.2) to `mD`.  The scalar `m^q` at finite places and at infinity is
again one determinant section.  It may be booked in an adelic ledger once;
it is not a second finite charge in addition to the Smith divisor of `mD`.

## 3. Based-map covariance of the quotient leverage

There is a compatible vector-level identity, but it requires transporting
the whole Gram and endpoint map.  For a full-row-rank endpoint

```text
P:E -> Y
```

with source Gram `G`, the minimum-energy target Gram is

```text
H_P=(P G^(-1) P^T)^(-1).                            (3.1)
```

Under the same source coordinate change

```text
P'=P U,       G'=U^T G U,                           (3.2)
```

one has exactly

```text
P' (G')^(-1) (P')^T=P G^(-1) P^T.                  (3.3)
```

Thus a large unimodular shear costs nothing when the endpoint map and Gram
are transported together.  If one changes `P` but leaves `G` fixed, or
compares with an independent weighted Gram, (3.3) says nothing.  Moreover,
determinant equality alone does not control individual vectors, evaluation
functionals, or operator condition numbers.

## 4. Actual `B=5` two-node instance

The emitted matrices are

```text
C=[1 3; 1 6],              det C=3,
A=[1 -1; 0 1],             det A=1,
R=[92870746128082648078624681843378474556399010528  -990880947720;
    571769745001634505115864357772747310671123717   -6100475881],
                            det R=72,
B=[216698407632192845516790924301216440961891340472
   -123827661504110197438166242457837966405492329944;
     1334129405003813845270350168136410393599447300
      -762359660002179340154485810363663082928323583],
                            det B=24.                (4.1)
```

Exact multiplication gives

```text
R A=B C,             72=24*3.                        (4.2)
```

For every positive top Gram `G_T2`,

```text
det(A^T G_T2 A)=det G_T2.                           (4.3)
```

For every positive bottom Gram `H_T2`, (0.4) holds.  Consequently the
relative finite factor 24 and the determinant of the pulled-back bottom
Gram are one normalized same-plane quantity.  Charging `24` and then also
charging the full determinant factor `24^2` as an independent loss is a
double count.

This statement is actual for the unlabelled diagram (4.2).  In the old
dictionary the shear sends `E_1` to `-tau_5+sigma_*`, so it does not preserve
the old declared label owners.  The subsequent audit
`T4-B5-SHEARED-EXTENSION-DIRECTION-ABSORPTION-AUDIT.md` repairs this at the
fixed packet by declaring the actual rational extension direction

```text
sigma_tilde=sigma_5^q-tau_5^prim,
E_0 -> tau_5^prim,       E_1 -> sigma_tilde.
```

It constructs the fixed-packet label-preserving diagram and transports the
actual local weighted Gram by `A^T G_wt A`.  Its source denominator is
`197192`, only a factor four over the old normalized sigma direction.  The
new direction is not integral in the old cap and no all-`B` stabilized chain
is constructed.  Therefore the global Roy/T2 use remains conditional:

```text
if the growing label/chain/evaluation map extends the fixed-packet direction
and the actual T2 metrics are pulled back through the same based maps, then
the determinant-line comparison adds no extra shear metric loss beyond the
one finite normalized section.                                             (4.4)
```

The fixed `B=5` instance of the antecedent is proved; its growing version is
not.

## 5. Literal T4 and the two-node extension shear

The literal reduction

```text
D_T4,X ~_Z I_(8m) direct_sum [g_x P | 0]            (5.1)
```

is already an actual same-object based reduction.  When its source Gram is
transported through the emitted splitting, deleting the unit directions
uses the Schur quotient (1.1).  Equations (0.1)--(2.4) show that off-diagonal
unitriangular shear coefficients are not an additional determinant-line
loss.  The scalar `g_x^r` is likewise cancelled once by the existing
same-object Arakelov saturation identity.

The augmented extension reduction uses rational unitriangular shears

```text
U_N=[I -Y_N;0 I],       V_N=[I -X_N;0 I].            (5.2)
```

Their determinant is one.  If the emitted decomposition identifies the
eliminated extension subspace and the retained certificate quotient so that
(5.2) is flag-preserving, their off-diagonal blocks cause zero **quotient
determinant** distortion by (0.1).  This is conditional until the actual
growing blocks `P_N,C_N,R_N`, the quotient flag, and the weighted Gram are
emitted in one set of bases.  The norm bounds on `X_N,Y_N` remain necessary
for the stronger vector-level comparison used when (3.2) is unavailable.

## 6. Exact distortion formula for an external metric

Suppose the literal quotient has Schur Gram `S_lit`, while an external T2
metric pulled back by the induced quotient map `D` is `D^T S_T2 D`.  The
uncancelled determinant correction is exactly

```text
delta_ext
 =1/2 log(det S_lit)
  -1/2 log(det(D^T S_T2 D))
 =1/2 log(det S_lit/det S_T2)-log|det D|.            (6.1)
```

When the finite index `|det D|` belongs to this same section, combining it
with (6.1) leaves only

```text
1/2 log(det S_lit/det S_T2).                         (6.2)
```

Equation (6.2) is the precise residual metric gate.  It is zero for a
transported same-object metric.  It is not known to be zero, or even
subcritical, for the actual global Roy and weighted T2 metrics because the
growing based map and `G_T2,N` have not been constructed together.

## 7. Status boundary

Actual:

- block Schur covariance and the normalized Schur--Smith identity;
- the literal T4 same-object reduction with its transported Schur metric;
- the unlabelled `B=5` square and its `1`, `3`, `24`, `72` determinant
  ledger;
- exact cancellation of the B5 bottom index against its pulled-back Gram
  determinant on that same plane.

Conditional:

- zero determinant-line cost for the two-node or extension shears, provided
  they preserve the declared eliminated flag and all metrics are transported
  through the same actual based maps;
- the rational-denominator version, provided its integral clearing map and
  finite owner are the already declared ones.

Open:

- extension of the fixed-packet label-preserving B5 map to the growing chain;
- the actual growing `S_I,T,J` and global weighted `G_T2,N`;
- the residual determinant ratio (6.2) for Roy versus T2;
- vector-level/evaluation compatibility and subcritical condition-number
  bounds when exact transported covariance cannot be used.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_roy_literal_t2_determinant_metric_block_shear.py
```

The checker uses only small exact rational matrices.  It verifies (0.1),
(2.4), (3.3), the actual B5 commuting square and determinant ledger, and
the B5 normalized Gram identity.  It does not construct the missing global
Roy/T2 objects.
