# Rectangular Birkhoff interpolation as the terminal model

## 1. The matching rectangular scheme

Put

```text
B=2L+1,       m=L+1,       M=Bm.                 (1.1)
```

Consider the rectangular node set

```text
Z={0,...,B-1} x {0,...,B-1}                      (1.2)
```

and, at every node, the rectangular divided-derivative set

```text
A={0,...,L} x {0,...,L}.                          (1.3)
```

There are `B^2m^2=M^2` Hermite data.  The natural interpolation space is
the complete monomial rectangle

```text
R_M=span{x^r y^s:0<=r,s<M}.                       (1.4)
```

### THEOREM 1.1 -- RECTANGULAR HERMITE REGULARITY

Evaluation of the divided derivatives (1.3) at (1.2) gives an isomorphism

```text
R_M -> direct_sum_((k,l) in Z)
       K[x,y]/((x-k)^m,(y-l)^m).                  (1.5)
```

### Proof

In one variable this is ordinary confluent Vandermonde interpolation at the
`B` distinct nodes, each with multiplicity `m`; its dimension is `M` and its
determinant is nonzero.  The bivariate matrix is its Kronecker square, so it
is invertible.

Crainic's rectangular-derivative theorem gives the corresponding uniform
Birkhoff statement: for rectangular nodes and a rectangular derivative set,
regularity forces the complete rectangle (1.4), and regularity reduces to the
two univariate schemes.

## 2. Identification of the source data

After the finite binomial frequency transform, the source indices are

```text
(i,j,k,l),
0<=i,j<=L,       0<=k,l<B.                       (2.1)
```

This has exactly the node/derivative cardinality of (1.2)--(1.3).  On the
Weyl associated graded, the rectangle indices `(i,j)` act as the two
derivative multiplicities at the spectral nodes.  However, the actual factors

```text
z^i(1+t)^i,       z^(-j)(1+t)^j                  (2.2)
```

also create lower confluence terms and angular shifts.  Notes 62, 70, and 75
show that these corrections are triangular before the finite-source crossing;
extending that identification to the terminal square is part of the row
comparison below.  At this stage (1.5) is an exact candidate model with the
right source cardinality and associated-graded derivative structure, not an
already established column equivalence.

## 3. The only missing comparison

Let `Q_L` be the square row set consisting of:

1. all central-interval rows at orders below `T_L`;
2. the Krawtchouk quota comb at order `T_L` from note 99.

Both `Q_L` and `R_M` have cardinality `M^2`.  Let `H_L` be the rectangular
Hermite matrix of Theorem 1.1 and `J_L(Q_L)` the selected actual coefficient
matrix after the invertible source transforms.

### TARGET ROW-TO-BIRKHOFF-RECTANGLE

Construct an `M^2` by `M^2` row matrix `R_L` such that

```text
J_L(Q_L)=R_L H_L,                                 (3.1)
```

and prove `det R_L!=0`.  More precisely, filter both sides by cone boundary
depth and show that the associated-graded matrix of `R_L` is block
triangular, with diagonal blocks given by:

```text
the rectangle binomial determinants of note 82,
the odd Veronese matrix factorization of note 63,
the Krawtchouk parity quotas of note 99.           (3.2)
```

Then Theorem 1.1 and (3.1) prove
`KRAWTCHOUK-COMB-POSITIVITY`, hence finite-source saturation.

## 4. Why the published theorem is not yet the proof

The actual rows are indexed by shared radial order and angular weight.  They
are Motzkin sums (note 97), not visibly the monomials in the full rectangle
(1.4).  Crainic's theorem proves regularity once the row space is identified
with that rectangle; it does not supply the comparison `R_L`.

The 791-digit determinant in note 98 has large prime factors not present in
the elementary confluent Vandermonde determinant.  Those factors must occur
in `det R_L`, confirming that the comparison is a genuine path-sum matrix,
not a unitriangular change with diagonal one.

This isolates the remaining unpointed problem more sharply than the raw
terminal determinant: the rectangular Hermite interpolation is already
perfect, and only the shared-order cone row transform remains.

## 5. Raw comparison is not filtered triangular

The exact checker

```text
tools/analyze-birkhoff-row-transform.py
```

forms the naive comparison `J_L(Q_L)H_L^(-1)`.  At `L=1` it is invertible,
as it must be from the known terminal determinant, but it is not triangular
for the raw total-degree filtration.  For example, the row labelled
`(q,n)=(0,0)` has support on 26 of the 36 rectangular monomials and spans
total degrees from `0` through `10`.

### BARRIER RAW-BIRKHOFF-TRIANGULARITY

The original centered rows cannot be compared directly with the standard
Hermite rectangle by radial degree.  The lower/upper cone gauges and their
Cech transition from notes 88--94 must be applied before (3.1) can have the
block-triangular associated graded stated in (3.2).  Rectangular Birkhoff
regularity without this gauge step is not a proof of terminal saturation.
