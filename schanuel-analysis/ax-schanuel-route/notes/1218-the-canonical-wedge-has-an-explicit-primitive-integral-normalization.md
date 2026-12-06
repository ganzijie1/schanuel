# The canonical wedge has an explicit primitive integral normalization

The denominator pattern of the canonical minor in Note 1217 is not
irregular.  Exact row and column contents have closed formulas, and after
removing them the matrix is experimentally unimodular.

## 1. The rational matrix

Retain the notation and row/column sets of Note 1217:

\[
 M_{(r,t),(j,a)}=
 {1\over n!}{2s+1-a\choose k},                      \tag{1}
\]

where

\[
 n=2s+2+r-j-a,
 \qquad k=a+2j-2r+t-2.                              \tag{2}
\]

## 2. Exact row denominators

For every retained row `(r,t)`, put

\[
 L_{r,t}=\min\left(3s-2-r+t,
                    2s+1+\left\lfloor {t\over2}\right\rfloor\right).
                                                               \tag{3}
\]

The exact least common multiple of the reduced denominators in that row is

\[
 \operatorname{lcm}_{(j,a)}
 \operatorname{den}M_{(r,t),(j,a)}=L_{r,t}!.        \tag{4}
\]

Thus

\[
 A_{(r,t),(j,a)}=L_{r,t}!M_{(r,t),(j,a)}            \tag{5}
\]

is integral.  Formula (3) is the minimum of the two active factorial
boundaries: the sloping source edge and the parity/Hermite edge.

The equality (4), rather than only its finite audit, is proved in Note 1221.

## 3. Exact column contents

For a column `(j,a)`, put

\[
 h_{j,a}=\min\left(\left\lfloor {a\over2}\right\rfloor,
                    s-j-2\right).                   \tag{6}
\]

The audited exact content of the integral column in (5) is

\[
 \gcd_{(r,t)} A_{(r,t),(j,a)}=h_{j,a}!.             \tag{7}
\]

Note 1221 proves the all-order divisibility `h_(j,a)! | A_(r,t),(j,a)`.
The reverse assertion that the whole column has no larger common divisor is
still an all-order proof obligation.  Subject to that exact-content
assertion, the primitive normalization is

\[
 U_{(r,t),(j,a)}=
 {L_{r,t}!\over h_{j,a}!\,n!}
 {2s+1-a\choose k}                                  \tag{8}
\]

is a primitive integer matrix.

## 4. Unimodular law

Exact arithmetic through `s=10` gives

\[
 \boxed{\det U_s=(-1)^{\lfloor(s-1)/2\rfloor}.}      \tag{9}
\]

Equivalently,

\[
 \det M_s=(-1)^{\lfloor(s-1)/2\rfloor}
 {\prod_{j=1}^{s-2}\prod_{a=0}^{2s-3}h_{j,a}!
  \over
  \prod_{(r,t)\in\mathcal R_s}L_{r,t}!}.            \tag{10}
\]

Formula (10) explains the previously observed reduced numerator `+/-1`:
the residual integer determinant is itself a unit.

**All-order update.**  Note 1232 proves the primitive wedge theorem for
every `s>=3`: after a stretched-Ferrers chain reordering the raw matrix is
block upper triangular, every diagonal chain is a two-parity Pascal
matrix, and

\[
                         \det U_s=(-1)^{\lfloor(s-1)/2\rfloor}.
\]

Consequently the exact column content in (7), unimodularity in (9), and
the rational determinant formula (10) are no longer finite-order
conjectures.

The equality (4) and integrality of (8) are proved in Note 1221.  Together
with Note 1232 they give the following theorem.

## 5. All-order theorem

> **Primitive wedge theorem.**  The integers in (8) are well-defined and
> the resulting matrix is unimodular with determinant (9).

The proof is the block-triangular Pascal-chain factorization of Note 1232.
In particular, the divisibility in Note 1221 plus unimodularity forces the
column contents to be exactly (7), with no additional common factor.

## 6. Verification

Run

```text
python tools/check-interior-canonical-wedge-minor.py 3 4 5 6 7 8 9 10
```

For every order the checker verifies the exact row lcm (4), exact column
gcd (7), integral entries (8), determinant (9), all omitted wedge rows,
and the terminal block diagonals.
