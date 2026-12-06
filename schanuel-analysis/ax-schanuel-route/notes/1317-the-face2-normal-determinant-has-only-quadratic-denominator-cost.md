# The FACE-2 normal determinant has only quadratic denominator cost

## 1. The residual determinant

Notes 1308--1309 identify every leading depth-two flag with

\[
 D_d=\det\left({2H_{i+j+2}\over i+j+3}\right)_{0\le i,j<d},          \tag{1.1}
\]

up to signs and unit Toeplitz factors, and prove `D_d != 0` for every
`d>=1`.  Note 1311 shows that an actual FACE-2 body is either one such
factor or a product of two such factors.

For the global determinant ledger, nonvanishing alone is insufficient.
The denominator of (1.1), however, has a uniform quadratic bound.

## 2. One common denominator

Put

\[
                         \Lambda_d=\operatorname{lcm}(1,2,\ldots,2d+1).
\]

For `0<=i,j<d`, set `n=i+j+2`.  Then `n<=2d`, and

\[
 \operatorname{den}(H_n)\mid\operatorname{lcm}(1,\ldots,n)mid\Lambda_d,
 \qquad n+1\mid\Lambda_d.                          \tag{2.1}
\]

Therefore

\[
                         \Lambda_d^2 {2H_n\over n+1}\in\mathbf Z.     \tag{2.2}
\]

Multiplying every row of (1.1) by `Lambda_d^2` gives an integral matrix.
Consequently

\[
                         \Lambda_d^{2d}D_d\in\mathbf Z.               \tag{2.3}
\]

Since Note 1309 proves that this integer is nonzero,

\[
 \boxed{|D_d|\ge\Lambda_d^{-2d}.}                                   \tag{2.4}
\]

Using the standard Chebyshev bound

\[
 \log\operatorname{lcm}(1,\ldots,n)=\psi(n)=O(n),                   \tag{2.5}
\]

we obtain

\[
                         \boxed{-\log|D_d|=O(d^2).}                  \tag{2.6}
\]

This is an arithmetic lower bound at the specified real embedding; it is
not merely a positivity statement for the moment representation.

## 3. Products occurring in the actual FACE-2 body

In Note 1311, let `b` be the FACE-2 order and `d=L+1`.  The body factor is

\[
 D_b
 \quad\hbox{or}\quad
 D_dD_r,\qquad b=d+r.                              \tag{3.1}
\]

Since `b,d,r=O(L)`, applying (2.6) to each factor gives

\[
 -\log|\det(\mathrm{FACE2})|=O(L^2),              \tag{3.2}
\]

apart from the already declared unit shears and the `+/-1` exceptional
exchange.  Thus FACE-2 does not create an `L^2 log L` denominator loss.

## 4. Where the remaining arithmetic wall lies

After the universal confluent Vandermonde is removed as required by Notes
269, 285, and 316, the current residual normal determinant consists of:

1. unit Ferrers/Hermite shears;
2. FACE-2 factors, now bounded by (3.2);
3. FACE-1 reciprocal-log/Gregory Hankel factors;
4. the pointed amplitude factor, a unit after inverting `alpha`.

Hence the only unresolved possible logarithmic loss inside the newly
closed local normal block is FACE-1.  Its positive-shift determinants use
Gregory coefficients, whose individual factorial denominators make the
entrywise estimate `O(L^2 log L)` and are too coarse.  The next arithmetic
target is a determinant-level denominator/content formula for those
Gregory Hankel minors, analogous to (2.3), rather than another proof of
their nonvanishing.

The exact regression

```text
python tools/check-face2-hankel-denominator.py --max-order 24
```

verifies (2.3) with rational arithmetic and reports the much smaller
reduced denominators.

