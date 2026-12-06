# The lambda--Schur residual is a Smith filtration

Status: exact finite-dimensional lemma and reproducible calculations in
degrees `L=2,3`.  The filtration closes for the explicit graded staircase
proposed in Note 1027, so the finite choice of columns is no longer circular.
This is evidence for, not a proof of, the uniform central-minor assertion of
Note 1022: no all-`L` formula for its Smith layers is known.

## 1. Normalize the deformation

Use the node columns `(i,j,u,v)` of Note 1023 and replace

```text
(1+x)^(i+j) by (1+lambda x)^(i+j).
```

Factor `lambda^(i+j)` from column `(i,j,u,v)` and one additional
`lambda^(-1)` from every odd row.  The remaining powers have one parity, so
with

```text
t=lambda^(-2)
```

the chosen square central minor becomes

```text
A(t)=A_0+t A_1+...+t^L A_L.                       (1.1)
```

Here `A_g` is exactly `lambda_gap_matrix(...,g)` in the checker.  In
particular `A_0=V_L`, the deficient leading matrix of Note 1023.

## 2. Why repeated first projections are not enough

For `m>=1`, let `T_m` be the block lower-triangular Toeplitz matrix

```text
T_m = ( A_(r-s) )_(0<=s<=r<m),                    (2.1)
```

where `A_h=0` outside `0<=h<=L`.  Thus `T_m` is the matrix of multiplication
by `A(t)` on vectors modulo `t^m`.  Its kernel contains precisely the
truncated lifts

```text
x_0+t x_1+...+t^(m-1)x_(m-1)
```

whose image vanishes modulo `t^m`.  This incorporates all successive
Feshbach corrections.  Merely projecting `A_m` from `ker A_0` to
`coker A_0` is correct only for the first correction.

### Lemma 2.1 -- residual/Smith identity

Suppose `A(t)` is nonsingular over `K((t))`, and its Smith exponents over
`K[[t]]` are

```text
nu_1,...,nu_N >= 0.
```

Put `kappa_m=nullity(T_m)`, `kappa_0=0`, and

```text
d_m=kappa_m-kappa_(m-1).                           (2.2)
```

Then

```text
kappa_m=sum_i min(nu_i,m),
d_m=#{i: nu_i>=m}.                                (2.3)
```

Consequently `d_m` is nonincreasing.  The number removed at the `m`-th
effective Schur stage is `d_m-d_(m+1)`, and

```text
ord_t det A(t)=sum_(m>=1) d_m.                    (2.4)
```

### Proof

Smith reduction multiplies `A(t)` on the left and right by matrices
invertible over `K[[t]]`; reduction modulo `t^m` preserves kernel dimension.
For the scalar map `t^nu` on `K[t]/(t^m)`, the kernel has dimension
`min(nu,m)`.  Summing the scalar blocks proves (2.3), and (2.4) follows by
counting each positive exponent once for every `m<=nu`.  QED.

This lemma is the rigorous version of the desired multilevel
theta/Schur lift: a direction may survive several levels even though
`A_2,A_3,...` vanish, because its corrected representatives feed back
through `A_1` and `A_2`.

## 3. A non-circular finite staircase

Order every node column by

```text
(i+j+u+v,i,j,u,v)                                 (3.1)
```

and take the first `G_L(Q_L)` columns.  This definition uses only `L` and
the proved row count, not the rank of the matrix.  It is uniformly a product
lower set: decreasing any coordinate lowers the first weight by one and
therefore moves the column strictly earlier in the order.  Direct calculation
gives full rank at `lambda=1` for `L=1,2,3`, with sizes `27,208,761`.  Hence
these three finite minors are genuine certificates for the explicit candidate
of Note 1027.  The following Smith calculations use this staircase.

The boundary also has a closed, rank-independent description.  Put `B=2L+1`
and, with `binom(n,4)=0` for `n<4`, define

```text
H_L(w)=sum_(0<=a,b<=2) (-1)^(a+b) binom(2,a)binom(2,b)
       binom(w-a(L+1)-bB+4,4).                    (3.2)
```

Inclusion--exclusion says that `H_L(w)` is the number of box points
`(i,j,u,v)` of total weight at most `w`.  If `w_L` is the least integer with
`H_L(w_L)>=G_L(Q_L)`, then `Lambda_L` consists of every point of weight less
than `w_L` plus the first
`G_L(Q_L)-H_L(w_L-1)` points of weight `w_L` in lexicographic order.  Thus
both the staircase and its partial last shell are explicit for every `L`;
only the determinant argument remains open.

## 4. The complete `L=2` filtration

On the 208-column graded staircase, two primes give the same table:

| `m` | `rank T_m` | `kappa_m` | `d_m` | newly resolved |
|---:|---:|---:|---:|---:|
| 1 | 196 | 12 | 12 | 196 at level zero |
| 2 | 396 | 20 | 8 | 4 |
| 3 | 596 | 28 | 8 | 0 |
| 4 | 804 | 28 | 0 | 8 |

Thus the positive Smith exponents have multiplicities

```text
nu=1: 4,   nu=3: 8,                                  (4.1)
```

and `ord_t det A(t)=28`.  The rank-eight resolution at the fourth
Toeplitz level is invisible to a single kernel--cokernel projection.  It is
the first concrete reason to keep the whole lifting filtration.

For comparison, the lexicographic RREF-discovered staircase of Note 1023
has residuals `12,9,8,1,0`, Smith multiplicities
`nu=1:3,nu=2:1,nu=3:7,nu=4:1`, and determinant order 30.  Smith exponents
depend on the minor; closure does not.

## 5. The complete `L=3` filtration

For the 761-column explicit graded staircase, the residual dimensions are

```text
d_1,...,d_6 = 42,28,26,13,2,0.                   (5.1)
```

Equivalently the effective ranks, including the initial leading rank, are

```text
719,14,2,13,11,2.                                (5.2)
```

The positive Smith multiplicities are therefore

```text
nu=1:14, nu=2:2, nu=3:13, nu=4:11, nu=5:2,       (5.3)
```

and `ord_t det A(t)=111`.  Again the pattern is layered rather than a
monotone reflection of the raw coefficient ranks.

Nonzero determinant modulo either audited prime implies nonzero determinant
of this fixed integer minor over characteristic zero.  Since (3.1) defines
the minor without RREF, the remaining gap is now its uniform all-degree
nonvanishing, not the identification of the finite column sets.

## 6. What a uniform proof must now explain

The leading defects `12,42` are not permanent obstructions: the full Schur
filtration resolves them.  The next all-degree target can be stated without
ambiguous projections:

1. prove that for the explicit `Lambda_L` of (3.1)--(3.2), the Toeplitz residual
   `d_m` eventually vanishes;
2. preferably identify a combinatorial statistic whose distribution is the
   Smith multiplicity `#{nu_i=m}`.

The small-degree sequences suggest that a proof should grade chains by
their *lifting length*, not only by amplitude gap `g`: for `L=2` the
polynomial has degree two, but a Smith chain of length four occurs; for
`L=3` chains reach length five.  No formula for these lengths is asserted
here.

There is a precise link to Notes 1024--1025.  In their Laurent--Birkhoff
coordinates, inserting `t` replaces the parity symbols by

```text
E_m(t/Z),  O_m(t/Z).
```

Thus `A_g` is the `g`-step diagonal shift `(P,S)->(P+g,S+g)`, coupled to the
Cartesian node evaluation.  A Toeplitz-kernel vector is consequently a
corrected chain of diagonal shifts constrained by the moving quadrant
boundary.  This supplies a concrete candidate for a future combinatorial
statistic: `nu_i` should be the maximal lift length of an appropriate
boundary path.  The data above establish the lengths only after linear
algebra; they do not yet construct such paths or prove their independence.

## 7. Verification

Run

```text
python tools/check-lambda-schur-residual-filtration.py 1 2
python tools/check-lambda-schur-residual-filtration.py 3 --max-length 6
```

The checker uses the explicit graded staircase by default, reuses exactly
those integer-labelled columns at every prime, constructs (1.1), and
computes the Toeplitz ranks (2.1).  Pass `--staircase rref` to reproduce the
older lexicographic-pivot minor.  Degree three is substantially slower
because the last block matrix has size `4566 x 4566`.
