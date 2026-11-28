# Endpoint Taylor--hypergeometric reduction

Date: 2026-11-28

## 0. Result

Put `a=s-1`, `N=floor(s^2/2)`, and `M=N-a`.  After changing the row basis
from monomials to

```text
p_k(x)=(x-a)^k/k!,       0<=k<N,
```

the marked corner column `(j,r)=(a,a)` is exactly `e_a`.  The columns at
the endpoint `j=a` with `r<a` are `e_0,...,e_(a-1)`.  Write every remaining
column as a low block `B` and a high block `D`, where columns are indexed by
`d=1,...,a`, `r=0,...,a` and

```text
B[k;(d,r)] = (-d)^(k-r)/(k-r)!       if k>=r, else 0,
D[n;(d,r)] = (-d)^(a+n-r)/(a+n-r)!,
0<=k<a, 0<=n<M.                                      (0.1)
```

Then the exact corner quantity is

```text
S=D(I+B^tB)^(-1)D^t,
q_s=1/(1+e_0^t S^(-1)e_0).                          (0.2)
```

Equivalently,

```text
q_s^(-1)=1+min {z^t(I+B^tB)z : Dz=-e_0}.            (0.3)
```

These identities hold for every `s>=2`.  They retain the Euclidean metric;
no derivative column has been rescaled.

```text
ENDPOINT_TAYLOR_BLOCK_REDUCTION_ALL_S:     PROVED
WEIGHTED_MINIMUM_NORM_FORMULA_ALL_S:       PROVED
TRUNCATED_HYPERGEOMETRIC_COLUMNS_ALL_S:    PROVED
EXP_MINUS_C_S2_TEST_SEQUENCE:              OPEN
SCHANUEL_PROVED:                           FALSE
```

## 1. Derivation

In the Taylor basis,

```text
p_k^(r)(j)=(j-a)^(k-r)/(k-r)!  for k>=r.             (1.1)
```

Deleting the corner column gives the block matrix

```text
C = [ I_a  B ]
    [  0   D ].                                      (1.2)
```

The relevant entry of `(CC^t)^(-1)` is the first entry of the inverse Schur
complement.  Since

```text
DD^t-DB^t(I+BB^t)^(-1)BD^t
  =D(I+B^tB)^(-1)D^t,                                (1.3)
```

the matrix determinant lemma gives (0.2).  Alternatively, impose corner
coefficient one in a kernel vector.  The high equations are `Dz=-e_0`; the
endpoint low coefficients are forced to be `-Bz`, so its squared norm is

```text
1+||z||^2+||Bz||^2,
```

which proves (0.3).

## 2. Hypergeometric form

Set `ell=a-r`.  A high column is

```text
D[n;(d,r)]
 =(-d)^ell/ell! * (-d)^n/(ell+1)_n.                 (2.1)
```

Consequently its infinite generating function is

```text
sum_(n>=0) D[n;(d,r)] z^n
 =(-d)^ell/ell! * 1F1(1;ell+1;-d z).                (2.2)
```

The active problem uses the first `M` coefficients.  Thus a sharp corner
upper bound has become a simultaneous finite hypergeometric approximation
problem with both the number of arguments and the parameter range growing.

## 3. A sufficient explicit certificate

For any `g in R^M` with `g_0=1`, (0.2), the Rayleigh principle, and
`(I+B^tB)^(-1)<=I` imply

```text
e_0^tS^(-1)e_0 >= 1/||D^t g||_2^2,
q_s <= ||D^t g||_2^2/(1+||D^t g||_2^2).             (3.1)
```

Therefore the desired estimate

```text
q_s<=exp(-(c+o(1))s^2)
```

would follow from an explicit sequence `g^(s)` satisfying

```text
g_0^(s)=1,
sum_(d=1)^a sum_(r=0)^a
 |sum_(n=0)^(M-1) g_n^(s)(-d)^(a+n-r)/(a+n-r)!|^2
 <=exp(-(c+o(1))s^2).                               (3.2)
```

This is a more rigid target than a generic Remez inequality and a smaller
object than the original `N x s^2` Gram matrix.  It points toward multiple
Laguerre/Kummer approximation, growing-rank Type-I multiple orthogonality,
or a multilevel theta construction in the coefficient index `n`.

## 4. Iterated-integral form

Define the exponential-generating polynomial

```text
E_g(x)=sum_(n=0)^(M-1) g_n x^n/n!,
```

and let `I f(x)=integral_0^x f(t)dt`, with `I^0 f=f`.  Termwise
integration gives the exact identity

```text
(D^t g)_(d,r)
 =sum_(n=0)^(M-1)g_n(-d)^(a+n-r)/(a+n-r)!
 =I^(a-r) E_g(-d).                                  (4.1)
```

Thus (3.2) is equivalent to finding a polynomial of degree `<M` with

```text
E_g(0)=1,
sum_(d=1)^a sum_(ell=0)^a |I^ell E_g(-d)|^2
 <=exp(-(c+o(1))s^2).                               (4.2)
```

This is a discrete multilevel integral-Remez problem.  It is also a natural
entry point for perfect splines, optimal recovery, totally positive
truncated-power kernels, and theta-shaped Birkhoff interpolation.  A simple
product with equal root multiplicities kills only the `ell=0` layer; its
first integral near `-1` is not automatically exponentially small.  The
essential issue is simultaneous cancellation across the integral levels,
not merely high-order zeros at the grid points.

## 5. Limitation

Formula (3.1) is only a reduction.  No sequence satisfying (3.2) is yet
known.  Fixed-rank Kummer or Laguerre asymptotics do not apply uniformly to
`d,ell=O(s)` and `M=Theta(s^2)`.  In particular, this report does not prove
the observed `q_s=exp(-Theta(s^2))` law and does not prove Schanuel's
conjecture.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_endpoint_taylor_hypergeometric.py
```

The checker uses exact rational arithmetic for `s=2,...,5`, compares the
original Gram ratio with (0.2) and (0.3), and verifies every entry in (0.1).
