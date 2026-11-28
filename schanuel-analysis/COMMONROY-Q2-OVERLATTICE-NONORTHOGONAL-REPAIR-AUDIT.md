# CommonRoy q=2 overlattice and nonorthogonal repair audit

Date: 2026-11-27

## 1. Exact verdict

For the assembled record put

```text
A=G^T H G,  P=G A^(-1) G^T H,
D_can=G T A^(-1) G^T H,
q=381419249,  c=2288515494=6q.
```

The controlled-overlattice route exists but is expensive.  The
nonorthogonal integral route exists at index one only after changing the
metric on the ambient complement.  It is not a positive repair for the
original `H`.

```text
D-ONLY MINIMAL OVERLATTICE QUOTIENT                  (Z/q)^2
D-ONLY MINIMAL OVERLATTICE INDEX                     145480643507724001
P,D MINIMAL OVERLATTICE QUOTIENT                     Z/q + Z/q + Z/(6q)
P,D MINIMAL OVERLATTICE INDEX                        332934706744516884964171494
FIXED-H POSITIVE NONORTHOGONAL REPAIR                 IMPOSSIBLE
METRIC-CHANGED INTEGRAL REPAIR INDEX/DENOMINATOR      1 / 1
AMBIENT-H-IMMUTABLE SAME-OBJECT RETURN                FALSE
LABELLED-IMAGE (G,T,A) RETURN                         IDENTITY
CURRENT FINITE COMMON-WITNESS METRIC FIELD            NOT PRESERVED
GATE I / THETA GAIN / SCHANUEL                        OPEN
MASULLO_940_PAGE_ROUTE                                EXCLUDED_FALSE_PROOF
```

The last exclusion is permanent: the Masullo 940-page false-proof route is
not a source for this audit or for later methodology.

## 2. Minimal lowering-stable overlattice

The exact source lowering satisfies

```text
rank(T)=4, rank(T^2)=1, T^3=0.
```

Consequently `D_can^3=0`.  Both `D_can` and `D_can^2` have exact denominator
`q`.  Every `D_can`-stable lattice containing `Z^34` must contain

```text
Lambda_D = Z^34 + D_can Z^34 + D_can^2 Z^34.          (2.1)
```

Conversely (2.1) is stable, so it is the unique least such overlattice.
Writing it as `(1/q)K_D`, exact column HNF/Smith calculation gives

```text
Lambda_D/Z^34 = (Z/q Z)^2,
[Lambda_D:Z^34]=q^2=145480643507724001.               (2.2)
```

In a basis of `Lambda_D`, `D_can` is integral.  The original projection `P`
is not: its denominator remains `c`.  The original metric in this basis has
exact denominator `q^2`.  Thus the lowering-only overlattice does not repair
the complete positive comparison object.

The labelled columns remain integral: `G:Z^12 -> Lambda_D` has integral
coordinates, and `D_can G=G T` lands back in the original labelled image.
The inclusion of the labelled image is therefore literal, not silently
replaced by a new label packet.  A global isogeny return from all of
`Lambda_D` to `Z^34` requires multiplication by `q`; its degree is the index
`q^2`.

## 3. Minimal simultaneous positive-comparison overlattice

The relations

```text
P^2=P,  P D_can=D_can P=D_can,  D_can^3=0
```

show that the least lattice containing `Z^34` and stable under both operators
is

```text
Lambda_PD=Z^34+PZ^34+D_can Z^34+D_can^2 Z^34.         (3.1)
```

Using common denominator `c=6q`, exact Smith calculation gives

```text
Lambda_PD/Z^34 = Z/q Z + Z/q Z + Z/(6q) Z,
[Lambda_PD:Z^34]=6q^3
                  =332934706744516884964171494.       (3.2)
```

Both `P` and `D_can` are integral endomorphisms of this lattice.  The return
exponent is exactly `6q=c`; no smaller scalar sends the entire overlattice
back to `Z^34`.  The unchanged form `H` has exact denominator

```text
6q^2=872883861046344006
```

on `Lambda_PD`.  Clearing it is a separate metric cost.  Hence this route is
an exact repair, but not a denominator cancellation: the cyclic obstruction
has been moved into a fully visible isogeny and metric ledger.

Again `G` has integral coordinates in `Lambda_PD`, and the active equality
`D_can G=GT` is the original one.  The checker includes the return maps and
does not infer a result for the old lattice by forgetting them.

## 4. Integral nonorthogonal splitting

The Smith factors of `G` are `1^12`; hence `G(Z^12)` is primitive in
`Z^34`.  Deterministic row HNF supplies `U in GL_34(Z)` with

```text
UG=[I_12;0].
```

Let `L` be the first twelve rows of `U`.  It is an integral left inverse of
`G`.  For this record it has the particularly sparse form

```text
Lx=(x21,x16,x26,x27,x28,x29,x30,x31,x32,
    -x0+x21,-x1+x16,x33).
```

Define

```text
Q=GL,  D_int=GTL.
```

Then all entries are integral and

```text
Q^2=Q, QG=G,
D_int G=GT,
QD_int=D_int Q=D_int.                                 (4.1)
```

Thus an integral commuting lowering exists on the original lattice once
orthogonality to the fixed metric is dropped.  Its lattice index and rational
denominator are both one.

## 5. Why fixed-H positivity forbids this repair

Let `E` be any projection onto `im G`.  In the `H`-orthogonal decomposition
`im G + (im G)^perp`, it has block form

```text
E = [I  B; 0  0].
```

For `u in im G` and `v in (im G)^perp`,

```text
<u+v,E(u+v)>_H = ||u||_H^2 + <u,Bv>_H.
```

If `Bv` is nonzero, setting `u=-Bv/2` makes this value negative.  Therefore
positivity forces `B=0`, so `E=P`, the unique `H`-orthogonal projection.
The preceding integral-commuting no-go then applies.  There is no distinct
fixed-`H`, positive, nonorthogonal projection to search for.

For the explicit integral `Q`, the checker gives an integral witness `y`
with

```text
y^T H Q y = -1480508702243013142 < 0.                 (5.1)
```

So (4.1) cannot be advertised as a positive comparison under the old metric.

## 6. Exact complement-metric repair

There is nevertheless a controlled metric change which leaves every labelled
source pairing unchanged.  Put

```text
H_new=U^T diag(A,I_22) U.
```

This is integral and positive definite, and exact calculation gives

```text
det(H_new)=det(A)=c,
G^T H_new G=A=G^T H G,
Q^T H_new=H_new Q.
```

Hence `Q` becomes the positive orthogonal comparison for `H_new`, while
`D_int` remains integral and commuting.  The identity map on `Z^34` is the
explicit return map; `G`, `T`, all labelled columns, and their Gram `A` are
unchanged.  Only pairings involving the chosen 22-dimensional complement
change.  Within unimodular orthogonal completions preserving `A`, determinant
`c` is minimal because the complementary integral positive block has
determinant at least one; `diag(A,I_22)` attains it.

For the current `FiniteCommonRoyHypsAltLite` contract this change is material,
not merely a choice of invisible complement.  That record declares
`H=diag(I_24,M)`, so that the endpoint path and the ten PeriodFinite character
coordinates are orthogonal and the bottom block is the active metric `M`.
Exact comparison with `H_new` gives

```text
rank(H_new-H)=23,
rank((H_new)_(path,character))=10,
rank((H_new)_(path,path)-I_24)=6,
rank((H_new)_(character,character)-M)=10,
det(H)=1900,       det(H_new)=2288515494.
```

Thus no unimodular isometry can identify the two full metrized lattices, and
the old block-orthogonal PeriodFinite interpretation is not preserved.  The
metric-changed construction is a valid candidate only for the reduced
labelled-image consumer `(G,T,A)`.  To replace the current common witness it
must reconstruct the PeriodFinite tests, spectral denominator/counts and any
analytic height realization for `H_new`.

This yields the precise same-consumer boundary:

- if the labelled consumer consists of `(G,T,A)` on `im G`, this is a genuine
  same-consumer repair with identity return;
- if the type declares the full ambient metric `H` immutable, it is a changed
  object.  The identity return is not an isometry, positivity does not
  transport back, and Section 5 is the strict no-go.

The existing `FiniteCommonRoyHypsAltLite` is of the second type because its
`comparison_metric`, active `M` block and PeriodFinite orthogonality are
explicit fields.  Hence the construction does not close that record as it
stands.

No theta gain, global multiplicity, or Schanuel implication follows from
either interpretation.

## Reproduction

```powershell
python computations/check_commonroy_q2_overlattice_nonorthogonal_repair.py
```
