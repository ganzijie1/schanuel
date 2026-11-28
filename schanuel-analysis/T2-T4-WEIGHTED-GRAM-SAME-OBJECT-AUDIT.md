# T2 weighted Gram to T4 actual quotient: same-object audit

Date: 2026-11-26

## 1. Verdict

There is an exact same-object bridge for one finite **raw coefficient** packet,
but there is no same-object bridge from the all-parity T2 local weighted
terminal estimate to the actual T4 quotient.

The closed finite statement is

```text
M: Z^1164 -> Z^144,
Q_actual=ker([M|-E])/(ker(M) direct-sum 0),
T[M|-E]=[D_T2,fin|-E]diag(S,1),
G_raw=I,                 G_pull=S^T S.
```

It gives the exact pullback Gram

```text
Gram_G_pull(Q_actual)=9*(32317/2337)=96951/779.       (1.1)
```

The separate standard-Euclidean metric on the same integral quotient gives

```text
Gram_I(Q_actual)=32317/46740.                         (1.2)
```

This difference is expected: the metric is part of the object.  Neither
(1.1) nor (1.2) is the T2 all-parameter weighted falling/Birkhoff Gram.

The T2 local theorem instead concerns, for every `B>=5`, a rational terminal
four-bundle in a parity-dependent moving frame.  It proves a local coordinate
condition and reciprocal Pluecker bound, but does not construct an integral
endpoint quotient or an explicit positive Gram on the actual stabilized T2
source.  Consequently the desired weighted bridge is currently a precise
`NO_GO_MISSING_OBJECT`, not a failed numerical comparison.

## 2. Six-field crosswalk

### 2.1 Integral quotient

T4 has the literal saturated rank-one quotient

```text
Q_actual=ker([M|-E])/(ker(M) direct-sum 0),
im(M) intersect Z E=3 Z E.                           (2.1)
```

Its oriented generator is represented by `(z,3)`.  The finite raw T2 block
has primitive constant ideal `Z E`, and the controlled source map sends the
T4 quotient to three times that primitive quotient.  Thus even the proved
finite comparison is an index-three isogeny, not equality of integral
lattices.

The all-parity local T2 theorem supplies a rational four-dimensional terminal
image and fixed Pluecker charts.  It supplies no based integral lattice, no
saturation, and no distinguished rank-one quotient of the form (2.1).
Therefore equality of local terminal rank, Smith data, or nonzero minors
cannot identify its object with `Q_actual`.

The later `T2-LOCAL-PRIMITIVE-LATTICE-NORMALIZATION.md` canonically supplies
the **local** saturated lattice `span_Q(TerminalImage) intersect Z^n` with
polynomial based height.  This removes local denominator growth as an
obstruction, but still supplies no based map from that local lattice through
the other six T2 layers to `Q_actual` and no oriented rank-one identification.

Status: `OPEN` for the weighted bridge; `CLOSED_INDEX_3_ISOGENY` only for the
finite raw packet.

### 2.2 Basis

The actual T4 basis is the displayed 1164-column endpoint basis.  The finite
raw bridge uses the explicit repeated six-role block

```text
U_6 first row=(3,-9,0,0,-3,9),
det(U_6)=3,  ||U_6||_1=10,  ||U_6^-1||_1=4.          (2.2)
```

The T2 local weighted frame is assembled from falling jets, a constant kernel
flag, mode weights and a colour gauge.  Its terminal charts depend on parity,
and the local theorem records condition at most `189696 j^7`.  No displayed
map takes those based coordinates to the 1164 actual endpoint columns, nor to
the stabilized all-window endpoint.  The map `S` in (1.1) only connects the
finite raw coefficient basis at `q=2,A=1,B=1,L=2,K=3`.

Status: `OPEN`.

### 2.3 Metric

T4 fixes a positive source Gram and computes minimum energy on (2.1).  The
standard Gram and the finite raw pullback Gram are two different explicit
examples.  Keeping `M,E` and every Smith factor fixed while replacing the
constant source block metric `I` by `2I` doubles the leverage:

```text
L_2I(E;M)=2 L_I(E;M).                                (2.3)
```

Hence integral data cannot recover the metric.

T2's bound

```text
kappa_local <= 189696 j^7,
weighted reciprocal Pluecker height = O(j^45)         (2.4)
```

is a comparison inside a local moving frame.  It is not a matrix
`G_T2,N` on the actual stabilized source, and no identity
`G_pull=S_N^T G_T2,N S_N` has been proved.  In particular, (2.4) cannot be
substituted into the quotient Gram formula for (2.1).

Status: `OPEN`, with exact metric non-identifiability certificate (2.3).

### 2.4 Filtration

The T2 local terminal four-bundle is the last associated-graded piece of a
seven-layer regular-bulk filtration.  The central defect actually activates
all seven layers and a 28-dimensional defect image; it is not confined to the
terminal four-bundle.

The actual fixed T4 packet is split into a 16-row raw constant block and a
128-row four-face extension block with `C=0`.  This split is basis-specific to
the finite prototype.  The arbitrary-window endpoint must instead emit
`P_N,C_N,R_N` and a controlled null-homotopy for `C_N`.  There is no filtered
map carrying the seven T2 layers, the complete 28-dimensional central image,
and the terminal rank-one consumer to these actual endpoint blocks.

Status: `OPEN`.

The later audit `T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md`
constructs a full 45-dimensional based lattice bundle and positive exact
pullback Gram for the shared-mode colour ray.  This supplies a strict partial
provider for the integral and metric fields above.  It does not change the
`OPEN` status here: changing-mode transport, all-`B` rank-28 defect
attachment, cap-to-bottom energy and the map to `Q_actual` remain absent.

### 2.5 Quantifiers

The two proved statements have incompatible prefixes:

```text
T2 local:   for every B>=5, choose j by B=2j-1 or B=2j;
T4 actual:  one packet q=2,A=1,B=1,L=2,K=3.
```

The overloaded symbol `B` does not identify the parameters.  No theorem
gives, uniformly in the Roy cutoff and relation prime,

```text
for every fixed admissible p, there exists N0(p) such that
for every N>=N0(p),
  there are a T2 terminal parameter B_T2(N,p)>=5,
  an actual endpoint M_N,p,
  and compatible maps S_N,p,T_N,p.                   (2.5)
```

Thus an all-`B` local result and one fixed T4 packet cannot be composed.

Status: `OPEN`.

### 2.6 Charge owner

The finite raw packet has a coherent owner ledger:

```text
finite owner:       original T4 image generator a=3 / D_fin;
rank-one isogeny:   index 3, paid by that same finite owner;
archimedean owner:  the explicit pullback transition S;
forbidden charge:   transverse full-source determinant 3^18.
```

The denominator of the rational shear must divide the already-owned
`D_fin`; it must not be charged again at infinity.  Conversely, the local
T2 falling/flag/weight/gauge condition in (2.4) is already a local
archimedean transition.  A future `S_N` must factor the complete transition
and declare whether this local factor is contained in `S_N`; otherwise its
condition can be charged twice.

There is currently no single charge record containing both the weighted T2
transition and the actual T4 endpoint.  Therefore unique ownership is
`CLOSED` for the finite raw packet and `OPEN` for the weighted all-window
bridge.

## 3. Exact no-go statement

The present corpus does not define enough data for an equality or a
bidirectional Loewner comparison between the T2 local weighted object and
the T4 quotient.  Specifically, at least one member of each pair is absent:

```text
integral:    global L_T2,N through all seven layers and a based map to Q_actual;
metric:      G_T2,N and its pullback to the actual source;
filtered:    terminal/28-image map and P_N,C_N,R_N compatibility;
uniform:     one N,p-indexed family containing both sides;
ledger:      one finite/archimedean charge decomposition.
```

This is stronger than saying that a constant is unknown.  The expression
`Gram_T2(Q_actual)` is not yet well-typed.  The equality of ranks, local
surjectivity, matching Smith factors, or the finite `q=2` computation cannot
make it well-typed.

## 4. Minimal new lemma

The smallest sufficient provider is the following single same-object lemma.

**WeightedTerminalActualQuotientBridge.**  For every fixed admissible relation
prime `p`, choose a threshold `N0(p)` and, for every Roy cutoff `N>=N0(p)`,
construct:

1. an actual augmented endpoint `[M_N,p|-E_N,p]` and a stabilized T2 endpoint
   `[D_N,p|-e_N,p]`, with saturated source/target lattices;
2. based controlled-isogeny maps `S_N,p,T_N,p` satisfying

   ```text
   T_N,p[M_N,p|-E_N,p]
     =[D_N,p|-e_N,p]diag(S_N,p,1),                   (4.1)
   ```

   preserving the oriented constant and evaluation functional;
3. a positive Gram `G_T2,N,p` on that exact T2 source and the identity

   ```text
   G_actual,N,p=S_N,p^T G_T2,N,p S_N,p;              (4.2)
   ```

4. a filtered map from the complete T2 28-dimensional central defect image
   through all seven layers to `D_N,p`, whose terminal restriction is the
   fixed-parity chart used in the `O(j^45)` estimate;
5. a parameter assignment `B_T2(N,p)>=5` and subcritical joint bounds on the
   composite transition, terminal inverse and extension null-homotopy;
6. one owner equation

   ```text
   finite(S_N,p) divides D_fin(N,p),
   H_arch(composite)=H_local+H_extension+H_remaining, (4.3)
   ```

   where the summands are disjoint named factors, so the index three,
   falling/weight condition and rational-shear denominator are each paid
   exactly once.

Items 1--3 make the quotient Gram comparison well-typed.  Item 4 prevents a
terminal four-bundle estimate from bypassing the other six activated layers.
Item 5 repairs the quantifier mismatch.  Item 6 is the once-paid owner
certificate.  Removing any one of these items leaves one of the six audited
fields unresolved.

## 5. Consequence for the determinant tower

`WeightedTerminalActualQuotientBridge` would simultaneously instantiate the
two currently separate providers `WeightedTerminalEstimate` and
`MetrizedAugmentedEndpointBridge` on one family.  Only then may the T2 local
terminal bound be used as the `TERMINAL` field and the T4 finite divisor as
the `DET-COCYCLE` endpoint charge in `OncePaidDeterminantTower`.

Until that lemma is proved, the valid conclusion is:

```text
finite raw same-object bridge:             CLOSED;
all-parity local T2 terminal estimate:     CLOSED LOCALLY;
weighted actual-quotient same-object bridge: OPEN;
Schanuel Gate I consequence:               OPEN.
```

## 6. Machine-readable certificate

The companion certificate is
`computations/t2_t4_weighted_gram_same_object.json`.  Run

```text
python computations/t2_t4_weighted_gram_same_object_audit.py
```

The checker verifies the six-field verdict, exact rational metric values,
the fixed-packet/all-parameter quantifier mismatch, unique finite charge for
the raw packet, and the six mandatory clauses of the minimal new lemma.  A
`PASS` certifies this audit and no-go boundary; it does not close the bridge.
