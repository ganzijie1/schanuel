# The first A3 Bockstein is a boundary map

## 1. Exact first-amplitude coefficient

Put

```text
E=|e|,       r=(d_x+d_y)/2-L.                   (1.1)
```

The amplitude polynomial is

```text
(1+t)^E(2+t)^r
 =2^r+2^(r-1)(2E+r)t+O(t^2).                   (1.2)
```

Since `t=2 rho eta`, the first Bockstein is, up to a nonzero common unit,
multiplication by

```text
c(d_x,d_y) eta,
c(d_x,d_y)=2|e|+r mod 3.                       (1.3)
```

Equivalently,

```text
c=(3d_x-d_y)/2-L   if d_x>=d_y,
c=(3d_y-d_x)/2-L   if d_y>=d_x.                (1.4)
```

Thus the first differential is an explicit piecewise-linear weight on the
Ferrers amplitude triangle followed by the `A_3` class shift.

## 2. Residue decomposition

The leading map preserves the eight residue pairs `(i,j)` with equal
parity.  Multiplication by `eta` gives arrows

```text
(i,j) -> (i+1,j+1) mod 4.                       (2.1)
```

For each source block take the kernel of `A_0`; for the target block take
the cokernel of `A_0`; sandwiching `A_1` between these spaces gives the
first Bockstein block.

The exact computations through `L=7` show that only the four arrows

```text
(0,0)->(1,1),
(0,2)->(1,3),
(2,0)->(3,1),
(2,2)->(3,3)                                    (2.2)
```

are nonzero.  The four odd-to-even arrows vanish.  This is consistent with
the orientation of the two-periodic `A_3` matrix factorizations: the first
page exposes one parity of their generators, while the opposite arrows are
null-homotopic through the leading Bernstein image.

The vanishing statement is currently proved computationally in the stated
range; the required all-degree homotopy is part of the boundary lemma below.

## 3. Exact rank profiles

Order the four nonzero arrows as in (2.2).  Their ranks are

```text
L=1: (0, 2, 2, 2),       total 6;
L=2: (8, 6, 6, 4),       total 24;
L=3: (10,15,15,20),      total 60;
L=4: (28,23,23,16),      total 90;
L=5: (20,30,30,40),      total 120;
L=6: (48,38,38,26),      total 150;
L=7: (30,45,45,60),      total 180.             (3.1)
```

For odd `L=2m+1>=3`, this is exactly

```text
(10m,15m,15m,20m).                              (3.2)
```

For even `L=2m>=4`, it is exactly

```text
(20m-12,15m-7,15m-7,10m-4).                    (3.3)
```

Both sum to

```text
rank d_1=30(L-1),       L>=3.                   (3.4)
```

Consequently the candidate closed second Smith-tail count is

```text
tau_2=(L+1)^2(2L+1)^2-(41L^2-10L+5)-30(L-1)
     =(L+1)^2(2L+1)^2-41L^2-20L+25.             (3.5)
```

Formula (3.5) agrees with every exact value through `L=7`.  It remains a
candidate until the following lemma is proved for arbitrary `L`.

## 4. Boundary-count reduction

### TARGET FIRST-BOCKSTEIN-BOUNDARY-COUNT

Use the complements `E_d^i` from note 142 and the exact scalar (1.3) to
prove:

1. odd-to-even arrows factor through the leading image and hence vanish on
   first-page homology;
2. even-to-odd arrows have bases indexed by four boundary strips of the
   Newton polygons;
3. deleting the points where `c(d_x,d_y)=0 mod 3` leaves the counts
   (3.2)--(3.3).

All ingredients are finite arithmetic progressions.  The period-three zero
set of `c` intersects each slope-one boundary strip periodically, so the
count is linear in `L`; the parity split produces the two displayed
formulas.

Proving this target establishes (3.4)--(3.5) for every degree and identifies
the first six endpoint families in the finite `A_3` resolution.

## 5. Checker

The exact block computation is implemented by

```text
tools/analyze-a3-first-bockstein.py.             (5.1)
```

It constructs only the eight leading residue blocks and four cross blocks,
then computes the induced kernel-to-cokernel maps over `F_3`.  No
equal-characteristic higher-digit approximation is involved.

### BARRIER NAIVE-POLYGON-DIFFERENCE

The diagnostic

```text
tools/analyze-a3-boundary-point-model.py
```

tests the tempting rule "count source standard monomials outside the target
polygon with nonzero scalar (1.3)."  It fails already in small degrees; for
example it predicts total rank `33` at `L=3`, while the exact rank is `60`.
The Bockstein acts on syzygies of the leading flag map, not merely on its
standard-monomial image.  Any proof of (3.2)--(3.3) must retain those
relations.

Restricting the exact obstruction to source columns on the three amplitude
edges gives a sharper fact.  For `L=3,4,5`, the union of the three edges has
the full obstruction rank in every residue arrow, while the strict interior
has rank zero.  This is the finite-matrix shadow of the interior gauge
triviality proved in note 146.
