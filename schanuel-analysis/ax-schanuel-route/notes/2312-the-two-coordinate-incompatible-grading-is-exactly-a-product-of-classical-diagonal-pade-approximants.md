# The two-coordinate incompatible grading is exactly a product of classical diagonal Padé approximants

There is a natural way to retain the separate `t` and `u` labels instead of
collapsing to `z=tu`.  It is genuinely multigraded, but its Schur complement
can be identified completely and yields no new determinant mechanism.

## 1. One-dimensional period isolation

On `[1/b,1]`, with measure `dx/x`, use row functions
\[
 f_0=1,\qquad f_a=(1-x)^a-1\quad(a>0),                \tag{1}
\]
and columns `1,x,...,x^m`.  Only the `(0,0)` entry contains `log b`; every
other entry is rational.  Let `K_m(b)` be the positive-index rational core,
and let `u_m,v_m` be its rational border vectors.  The Schur approximant is
\[
 \alpha_m(b)=u_m^tK_m(b)^{-1}v_m.                     \tag{2}
\]

## 2. Exact Padé identification

Define
\[
 Q_m(x)=\sum_{k=0}^m{m\choose k}^2x^k.                \tag{3}
\]
Let `P_m(x)` be the degree-`m` Taylor polynomial at `x=1` of
`Q_m(x)log x`.  The binomial identity behind (3) gives
\[
 Q_m(x)\log x-P_m(x)=O((x-1)^{2m+1}).                 \tag{4}
\]
Direct Schur elimination, equivalently the uniqueness of the diagonal Padé
approximant, gives
\[
 \boxed{\alpha_m(b)=\frac{P_m(b)}{Q_m(b)}.}            \tag{5}
\]
For example the first values at `b=2` are
\[
 {2\over3},\ {9\over13},\ {131\over189},\ {445\over642},\ldots
\]
and at `b=3` they are
\[
 1,\ {12\over11},\ {56\over51},\ {1460\over1329},\ldots.
\]

## 3. The two-coordinate interior packet

Take the special two-dimensional index `(0,0)` and all Cartesian positive
pairs.  The rational core is
\[
 K_m(2)\otimes K_n(3),                                 \tag{6}
\]
and the border vectors are tensor products.  Hence its exact Schur
complement is
\[
 \boxed{
 \log2\log3-alpha_m(2)\alpha_n(3).}                  \tag{7}
\]
This packet really keeps two incompatible labels, but after eliminating its
core it is simply the product of two independent classical Padé
approximants.  All core determinant factors are common to both affine
coefficients and disappear on primitive reduction.

## 4. Anisotropic audit

The error rates for the two coordinates differ, so equal orders are not
optimal.  Every pair `1<=m,n<=30` was evaluated after reducing the product
fraction completely.  A few isolated low-order forms have absolute value
below one, the best including `(m,n)=(2,3)` and `(5,4)`.  There is no
continuing negative-log corridor: the minimum on successive outer grid
boundaries becomes positive and grows after the small exceptions.

This is computational evidence, not an asymptotic impossibility theorem.
The exact identity (7), however, proves that this construction contains no
cross-coordinate determinant content beyond the already classical Padé
fractions.  Any successful multigrading must couple the two coordinate
cores before Schur elimination rather than take their Kronecker product.

Checker: `tools/check-note2312-pade-product-identification.py`.
Anisotropic scan: `tools/scan-note2312-anisotropic-pade-products.py`.
