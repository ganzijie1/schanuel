# The pointed Hermite--Ferrers cofactor has one top pole in the first five pages

Status: finite, independent modular audit for `s=1,...,5`.  This note is a
regression check for the all-`s` arguments in Notes 1065--1066.  It is not
another proof by extrapolation, and none of the finite computations below is
used to replace their Ferrers majorization or confluent-Vandermonde proof.

Let `C_s(t)` be the decreasing-`a`, increasing-`r` saturated chart of Note
1064, with rows `d=0,...,R_s-1`, where

\[
 R_s=2(s+1)^2,
 \qquad F_s={s(s+1)(3s^2+8s+7)\over3},
 \qquad M_s=s^2+3s+1.
\]

The audit uses the two primes `1000003` and `1000033`.

## 1. Toeplitz detection of the top inverse pole

Write

\[
 C_s(t)=A_0+A_1t+A_2t^2+\cdots
\]

and let `T_m(C_s)` be the lower block-Toeplitz matrix with `m` diagonal
blocks.  If the local Smith exponents are `e_i`, then

\[
 \nullity T_m(C_s)=\sum_i\min(e_i,m).             \tag{1}
\]

Moreover, projection of `ker T_m(C_s)` to its first `R_s` coordinates is
the space of initial vectors of Smith chains of length at least `m`.  Applying
the same construction to `C_s^T` detects the row support of the coefficient
of `t^{-m}` in `C_s^{-1}`.

At `m=M_s`, for every tested page and both primes:

* the right first-block projection has rank one and is supported only on the
  actual chart column
  \[
  c_*=(a,r,v)=(s,s,0);
  \]
* the transposed projection has rank one and is supported only on the last
  row
  \[
  d_*=R_s-1=2(s+1)^2-1;
  \]
* the nullities at widths `M_s,M_s+1,M_s+2` are all `F_s`.

Thus, in each tested residue field, the largest Smith exponent is exactly
`M_s`, it has multiplicity one, and the leading inverse coefficient has the
outer-product support

\[
 \operatorname{supp}[t^{-M_s}]C_s^{-1}
   =\{c_*\}\mathbin\times\{d_*\}.                \tag{2}
\]

Consequently the only cofactor on the minimal valuation layer is obtained by
deleting this row and this column.  This is stronger finite evidence than
checking only the value of one preselected minor.

## 2. Direct audit of the critical minor

Delete `d_*` and `c_*`, form the resulting `(R_s-1)` square matrix, and apply
the same Toeplitz-nullity calculation.  Its nullity is already stable at
widths `M_s,M_s+1,M_s+2`, and equals `F_s-M_s`:

| `s` | `R_s` | `F_s` | `M_s` | zero-based deleted row | zero-based deleted column | deleted type | critical valuation |
|---:|---:|---:|---:|---:|---:|:---:|---:|
| 1 | 8  | 12   | 5  | 7  | 4  | `(1,1,0)` | 7 |
| 2 | 18 | 70   | 11 | 17 | 7  | `(2,2,0)` | 59 |
| 3 | 32 | 232  | 19 | 31 | 10 | `(3,3,0)` | 213 |
| 4 | 50 | 580  | 29 | 49 | 13 | `(4,4,0)` | 551 |
| 5 | 72 | 1220 | 41 | 71 | 16 | `(5,5,0)` | 1179 |

The column number is uniformly `3s+1`.  In particular the data distinguish
the correct column `(s,s,0)` from the other selected level-`a=s` column
`(s,0,0)`.

## 3. Highest odd gap and sign

The independent outer-block jet inversion gives, for the highest odd gap

\[
 h=4s+1,
\]

the coefficient

\[
 [c_*]\,J_h^{-1}=-3s.                            \tag{3}
\]

This was evaluated exactly over `Q` for `s=1,...,5` (and the companion
checker of Note 1066 checks one additional page).  Thus the unique support in
(2) is also the actual nonzero Cauchy--Binet coefficient predicted by the
pointed proof; it is not an artefact of the finite fields.

With rows in increasing `d`, blocks in increasing `v`, and each actual block
in decreasing-`a`, increasing-`r` greedy order, the leading sign of the
critical **minor determinant** in the first five pages is

\[
 +,-,-,+,+
   =(-1)^{\lfloor s/2\rfloor}
   =(-1)^{s(s-1)/2}.                              \tag{4}
\]

The checker audits this using exact rational specializations at two small
positive values of `t`; the same signs follow from the exact block-jet
orientation, the negative coefficient `-3s`, and the positive pointed
confluent-Vandermonde determinant.  After including the usual checkerboard
factor `(-1)^{d_*+c_*}`, the signed cofactor has sign

\[
 (-1)^{s(s+1)/2}.                                \tag{5}
\]

Equations (4)--(5) depend on the declared ordering.  Nonvanishing and
valuation do not.

## 4. Scope of the evidence

Reduction modulo a prime can hide a characteristic-zero coefficient that is
divisible by that prime.  Agreement at two primes, stable Toeplitz widths,
and the exact rational sign/jet checks make accidental bad reduction very
unlikely, but they are still finite audits.  The all-`s` lower bound is the
weighted Ferrers assignment of Note 1065, and all-`s` attainment is the
pointed confluent minor of Note 1066.

Run

```text
python tools/check-pointed-hermite-ferrers.py
```

The program reconstructs the actual saturated chart rather than importing a
stored Smith list, scans both right and left top-chain supports, checks the
critical minor at three consecutive truncation widths, and repeats the
calculation at both primes.
