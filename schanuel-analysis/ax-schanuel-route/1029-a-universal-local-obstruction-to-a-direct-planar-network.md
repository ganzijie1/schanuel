# A universal local obstruction to a direct planar network

Status: exact no-go theorem for one natural LGV strategy.  The explicit
total-degree central matrix of Note 1027 cannot, under any row and column
orders, be the path matrix of an ordinary nonnegative planar network with
compatible boundary sources and sinks.  This does **not** disprove a
determinant-specific LGV formula after a nontrivial change of basis, nor a
signed Cauchy--Binet argument.

## 1. The obstruction is already in the trivial odd channel

For every `L>=1`, take the three central rows

```text
r=(0,-1),  s=(1,-2),  t=(1,0)                    (1.1)
```

and the three node columns

```text
a=(0,1,0,0),  b=(0,1,0,2),  c=(0,1,1,1).        (1.2)
```

The rows belong to the central band: at `q=0` it contains `[-L,L]`, and at
`q=1` it contains `[-L-1,L+1]`.  The columns belong to the total-degree
staircase of Note 1027.  This is immediate for `L=1`; for `L>=2` all three
have total degree at most three and occur among the first 35 unrestricted
quadruples, whereas `G_L(Q_L)>=208`.

Every row in (1.1) has odd parity, and every column in (1.2) has amplitude
degree `m=i+j=1`.  Hence Note 1024 uses

```text
O_1(w)=1,                                         (1.3)
```

so no nonconstant PF convolution is present.  Direct coefficient extraction
gives the universal block

```text
          a b c
      r [ 1 1 1 ]
M  =  s [ 0 2 1 ].                               (1.4)
      t [ 0 0 1 ]
```

Thus the difficulty occurs already in the Cartesian odd-channel evaluation
meeting the nonrectangular central truncation.  It is not caused solely by
coupling the even and odd PF towers.

## 2. No boundary ordering makes this block TN2

In the displayed orders, the three minors on rows `(r,s)` are

```text
Delta_ab=2,  Delta_ac=1,  Delta_bc=-1.            (2.1)
```

This is the local exchange conflict.  Reversing a row pair or a column pair
reverses the relevant minor signs, but there is no single choice that makes
all row-pair exchanges compatible.  Exhausting the six row orders and six
column orders gives the sharper statement

```text
min_(column orders) #{negative 2x2 minors} = 1    (2.2)
```

for each of the six row orders.  This 36-case statement is an exact finite
lemma on the fixed integer matrix (1.4), not numerical evidence.

Equivalently, (1.4) is not permutationally TN2.  Multiplying rows and columns
by signs does not help: the bipartite support graph of (1.4) is connected,
and preserving its nonnegative positive entries forces all row signs to be
equal and all column signs to be the same compatible sign.  Every `2x2`
minor therefore keeps its sign.

## 3. Consequence for LGV

The path matrix of a nonnegative planar acyclic network whose sources and
sinks occur in compatible boundary order is totally nonnegative by the
Lindstroem--Gessel--Viennot lemma.  Every submatrix is then TN2.  Equations
(1.4)--(2.2) therefore prove:

> **No-go theorem.**  For any `L>=1`, the whole central matrix on the
> total-degree staircase cannot be realized directly as such a path matrix,
> for any global ordering of its rows and columns.

This also rules out the simplest proposal in which the two-dimensional
Vandermonde evaluation is one planar network and the `E/O` PF convolutions
are appended as nonnegative bidiagonal layers.  The proposed first network
already fails before a nontrivial PF layer appears.

The theorem is deliberately narrow.  Three possibilities remain open:

1. apply an explicit triangular basis change before constructing a network;
2. represent only the selected full determinant, rather than every entry of
   the central matrix, by a cancellation-free family of paths;
3. use a signed Cauchy--Binet expansion with a sign-reversing involution,
   leaving one sign-coherent class.

Any successful network proof must therefore contain extra internal state or
an explicit cancellation mechanism.  PF positivity of `E_m,O_m` alone is
insufficient.

## 4. Verification

Run

```text
python tools/check-planar-network-local-obstruction.py
```

The checker derives (1.4) from the exact coefficient formula, checks all 36
row/column order pairs, and audits inclusion of (1.1)--(1.2) in the actual
central row set and total-degree staircase through `L=100`.  The uniform
membership proof and the fixed 36-case sign lemma establish the theorem for
all `L`; the larger finite membership audit is only a regression check.
