# Fixed-Roy adjacent primitive metric/exterior defect audit

Date: 2026-11-26

## 1. Verdict

For the literal fixed-Roy `3 x 8 / 2 x 8` adjacent packet, finite
primitive-content cancellation is exact:

```text
cont_3(M_*)/cont_2(B_*)=132/132=1.
```

In the original labelled source coordinates, however, the Euclidean norms
of the maximal-minor vectors have ratio `sqrt(74)`.  This is not an
intrinsic saturated determinant-line defect.  Under the already emitted
unimodular SKI source basis, both primitive maximal-minor vectors have norm
one and their ratio is one.  Thus the literal common adjacent exterior
endpoint is conservative.

This distinction is unavoidable.  A `3 x 8 / 2 x 8` integral SKI family
with returned factor one and saturated images can have raw Euclidean
maximal-minor ratio `sqrt(1+L^2)` for arbitrary `L`, while an integral
source shear sends every member to the same split endpoint with ratio one.
Consequently raw compound-vector norm growth, even after division by
finite content, cannot by itself be a production metric defect.

The smallest surviving production target must bind a fixed natural metric,
the actual Roy-small endpoint, and every source/target basis-change cost in
one object.  No such positive defect is proved here.

## 2. Exact literal packet

In the original ordered multiplier basis, the adjacent pair is

```text
M_* = [ 7 0 5 0 13 0  8 0 ]
      [ 0 0 0 0 -4 0 12 0 ]
      [ 0 0 0 0  9 0  6 0 ],

B_* = [ 0 0 0 0 -4 0 12 0 ]
      [ 0 0 0 0  9 0  6 0 ].                         (2.1)
```

The only nonzero boundary maximal minor is the minor on columns `5,7`
(one-based), equal to `-132`.  The only nonzero augmented maximal minors
are those on columns `1,5,7` and `3,5,7`, equal to `-924` and `-660`.
Therefore

```text
cont_2(B_*)=132,             ||Pluecker_2(B_*)||_2=132,
cont_3(M_*)=132,             ||Pluecker_3(M_*)||_2=132 sqrt(74).
                                                               (2.2)
```

After division by determinantal content, the primitive Pluecker norms are
respectively `1` and `sqrt(74)`.  Saturation removes the common factor
`132`; it does not make a coordinate Euclidean norm invariant under
`GL_8(Z)`.

## 3. Same-object exterior normalization

Use the primitive returned vector and complement already certified for
this packet:

```text
e_*=-2s_1+3s_3,
S=Z e_* direct_sum S_0,
P=[e_*,f_1,...,f_7],                 det P=-1.
```

In this common source basis,

```text
M_* P = [1  0]
        [0 B_0],

B_* P = [0 B_0],

B_0 = [0 0 0 -4 0 12 0]
      [0 0 0  9 0  6 0].                            (3.1)
```

There is one nonzero maximal boundary chart and one nonzero augmented
chart.  Both equal `-132`.  Hence both content-normalized exterior vectors
have Euclidean norm one.  The based exterior map

```text
J:Lambda^2 S_0 -> Lambda^3 S,       J(w)=e_* wedge w       (3.2)
```

identifies them isometrically in the declared adapted based metrics.  The
finite quotient and the Archimedean quotient are both exactly one.  This
is the metric form of the split-kernel common-bulk conservation theorem for
the first packet.

The original `sqrt(74)` records the non-orthogonal integral source change
between the labelled multiplier basis and the adapted SKI basis.  It may
be a legitimate chart-height cost when the original metric is required,
but it is not a free adjacent defect and cannot be counted without the
inverse basis-change cost.

## 4. Strict coordinate-defect no-go

For every integer `L`, define a padded adjacent pair on `Z^8` by

```text
B_L = [0 0 0 0 0 0 1 0]
      [0 0 0 0 0 0 0 1],

c_L = [1 L 0 0 0 0 0 0],
M_L = [c_L;B_L].                                         (4.1)
```

Both images are saturated, both determinantal contents are one, and the
returned factor is

```text
a_L=gcd(c_L(ker B_L))=gcd(1,L)=1.                         (4.2)
```

Nevertheless the primitive boundary Pluecker norm is `1`, while the
primitive augmented Pluecker norm is `sqrt(1+L^2)`.  This tends to infinity.
The unimodular source basis

```text
e_*=e_1,       f_1=e_2-L e_1,       f_i=e_(i+1)           (4.3)
```

puts `M_L` into `diag(1,B_L)` and makes the quotient one.  Thus there is no
basis-invariant positive defect that can be inferred from

```text
||primitive Pluecker(M)||_2 / ||primitive Pluecker(B)||_2. (4.4)
```

This is a strict no-go, not merely a failure of the first Roy packet.

## 5. Minimal possible production structure

A production positive metric/exterior defect would need all of the
following in one typed object:

```text
1. the actual fixed-Roy saturated adjacent matrices M_N=[c_N;B_N],B_N;
2. a metric fixed before any Smith/SKI basis choice and used also by the
   Roy-small Archimedean estimate;
3. primitive determinant-line coordinates at every finite place;
4. explicit norms/heights of all source and target shears, complements,
   saturation maps and localization denominators;
5. a residual advantage after subtracting those costs, on the same
   selected nonzero Sylvester endpoint.
```

Equivalently, any proposed gain must survive the replacement of a raw
compound norm by a condition-number-aware determinant-line quotient.  The
first packet has residual gain zero.  The family (4.1) shows why omitting
the condition/basis term makes the proposed gain unbounded and meaningless.

This report does not rule out a genuinely fixed-metric Roy-small defect in
the production family.  It proves that primitive-content cancellation and
adjacent rank alone cannot supply one.

## 6. Status

```text
FIRST PACKET FINITE CONTENT QUOTIENT                 1 EXACTLY
FIRST PACKET RAW PRIMITIVE EUCLIDEAN QUOTIENT        sqrt(74)
FIRST PACKET SAME-OBJECT SKI EXTERIOR QUOTIENT       1 EXACTLY
RAW PRIMITIVE COMPOUND NORM IS GL_Z-INVARIANT        FALSE
ARBITRARILY LARGE COORDINATE DEFECT AT a=1           PROVED
BASIS/COST-FREE POSITIVE METRIC DEFECT               STRICT NO-GO
PRODUCTION FIXED-METRIC POSITIVE DEFECT               OPEN
FINITE-CUTOFF FREA                                   OPEN
SCHANUEL                                             NOT CLAIMED
```

## 7. Checker

Run

```text
python computations/check_fixed_roy_adjacent_primitive_metric_defect.py
```

The checker uses exact integer arithmetic.  It verifies every maximal
minor, content and squared Euclidean norm in (2.2), the unimodular SKI
normalization and exterior conservation, and the full parameter family
(4.1) for a range of positive and negative `L`.  Its largest matrices are
`3 x 8`.
