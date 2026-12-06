# Generating functions diagonalize but do not compress the generic boundary

Status: exact generating-function reformulation and an exact raywise Schur
block, plus a uniform `Theta(L^4)` lower and upper bound for an unrestricted
coefficient-state realization.  This identifies the smallest obstruction to
the generating-function continuation proposed in Note 1035.  It does **not**
exclude compression after restriction to the special finite source image,
and it does not prove the central minor.

## 1. All four long recurrences become scalar symbols

For a coefficient array write the Laurent generating series

```text
F(t,z)=sum_(q>=0,n in Z) C_(q,n) t^q z^n.             (1.1)
```

The exact recurrences of Note 1032 are equivalent to

```text
A : F |-> z(1+t)F,          B : F |-> z^(-1)(1+t)F,
Z : F |-> exp(tz)F,         W : F |-> exp(t/z)F.       (1.2)
```

For example, the coefficient of `t^q z^n` in `exp(tz)F` is

```text
sum_(r=0)^q C_(q-r,n-r)/r!.                           (1.3)
```

Thus the apparently unbounded `Z/W` boundary exits are not four-variable
chaos: `Z` preserves the ray label `k=q-n`, and `W` preserves `l=q+n`.
They are ordinary lower-triangular exponential Toeplitz operators along two
transverse families of diagonal rays.

## 2. The moving central band cuts every ray in one interval

Let `Q=Q_L`, and let `I_q` be the central interval of Note 1035.  On a fixed
`Z` ray `k=q-n`, the condition `n in I_q` is

```text
-L+c(q) <= k <= L+2q-c(q).                            (2.1)
```

Because `c(q)` and `2q-c(q)` are nondecreasing, the
set of retained radial indices is an interval

```text
J_k={a_k,a_k+1,...,b_k} subset {0,...,Q-1}.            (2.2)
```

The reflected assertion holds on every `W` ray.  This gives an exact block
decomposition of either long convolution; no coefficient halo is needed to
describe its geometry.

## 3. Exact raywise Schur block

Fix a `Z` ray with central interval `J={a,...,a+m-1}`.  Split its input into
the exterior prefix `E={0,...,a-1}` and the central part `C=J`.  The central
output of multiplication by `exp(tz)` is

```text
g_C = T_m f_C + B_(m,a) f_E,                          (3.1)

(T_m)_(r,s) = 1/(r-s)!  for r>=s, else 0,
(B_(m,a))_(r,s) = 1/(a+r-s)!.                         (3.2)
```

Here `T_m` is unit lower triangular.  Eliminating the interior therefore
gives the normalized boundary Schur block

```text
T_m^(-1)g_C = f_C + S_(m,a)f_E,
S_(m,a)=T_m^(-1)B_(m,a).                              (3.3)
```

Its rank is

```text
rank S_(m,a)=rank B_(m,a)=min(m,a).                   (3.4)
```

This is uniform and elementary.  Put `h=min(m,a)`, take the first `h` rows
and the last `h` prefix columns, and reverse those columns.  The resulting
matrix is

```text
H_(r,j)=1/(r+j)!,  0<=r<h, 1<=j<=h.                  (3.5)
```

After row `r` is multiplied by `(r+h)!`, column `j` is the evaluation at
`r=0,...,h-1` of the monic polynomial

```text
prod_(d=j+1)^h (r+d),                                (3.6)
```

whose degree is `h-j`.  These columns have all degrees `h-1,...,0`, so their
evaluation determinant is a nonzero Vandermonde determinant.  This proves
(3.4) in characteristic zero.

Consequently the smallest exact statistic of an *arbitrary* exterior prefix
that preserves all its possible effects on this ray has dimension
`min(a,m)`.  Multiplication by the generating-function symbol has organized
the old exits, but it has not made their information low rank.

## 4. The generic boundary state is quartic, not finite width

Let

```text
R_Z(L)=sum_k min(a_k,b_k-a_k+1).                       (4.1)
```

By (3.4), this is the minimal generic boundary-state dimension for the
direct sum of all `Z` rays.  Reflection gives `R_W(L)=R_Z(L)`.

There are `O(Q_L)=O(L^2)` rays and every summand is at most `Q_L=O(L^2)`, so
`R_Z(L)=O(L^4)`.  The matching lower bound is also explicit.  For every
integer

```text
L^2 <= k <= 2L^2                                      (4.2)
```

and `L>=2`, the `Z` interval ends at `Q_L-1`.  Since `c(q)<=2L` before the
terminal cutoff,

```text
a_k >= (L^2-L)/2,             Q_L-a_k >= L^2/2.       (4.3)
```

Thus each of the `L^2+1` rays in (4.2) contributes at least `floor(L^2/4)`.
Therefore

```text
R_Z(L)=R_W(L)=Theta(L^4).                              (4.4)
```

For orientation, the exact generic ranks begin

| `L` | `Q_L` | rays | `R_Z(L)` | largest ray block |
|---:|---:|---:|---:|---:|
| 1 | 5  | 9   | 8    | 2 |
| 2 | 14 | 28  | 84   | 7 |
| 3 | 27 | 54  | 325  | 13 |
| 4 | 44 | 89  | 890  | 22 |
| 5 | 64 | 129 | 1904 | 32 |

This is the minimal clear obstruction: a Laurent/ordinary generating
function turns the long convolution into a scalar Toeplitz multiplier, but
central truncation creates full-rank reciprocal-factorial bridges.  A
generic coefficient-space Schur complement is therefore the same quartic
order as the ambient finite source and cannot yield the desired small block
recursion.

## 5. What remains viable for the central minor

The lower bound above is deliberately restricted to arbitrary coefficient
arrays.  Actual columns are in the highly special image

```text
y^(i-j)(1+t)^(i+j) exp(t(uy+v/y)).                    (5.1)
```

It is logically possible that the bridge (3.3), restricted to the explicit
total-degree staircase `Lambda_L`, has much smaller rank or admits
cancellation between the transverse `Z` and `W` ray decompositions.  Formula
(3.3) gives the correct block on which to test that possibility.  Any useful
continuation must exploit at least one of the following pieces of special
structure:

1. the finite exponential nodes `0<=u,v<=2L`;
2. the product lower-set shape of `Lambda_L`;
3. the two parity/Pascal channels of Notes 1024--1025;
4. cancellation in the coupled Smith filtration, rather than independent
   compression of the `Z` and `W` boundaries.

In particular, simply replacing exit coefficients by one generating
function per ray is an exact re-encoding, not a dimensional compression.
The next legitimate rank question is the rank of the direct sum of the
Schur blocks `S_(m,a)` **after restriction to `Lambda_L`**.  That question is
strictly smaller and source-specific; (4.4) does not answer it.

## 6. Verification

Run

```text
python tools/check-toeplitz-boundary-generating-function.py
```

The checker verifies (1.2), interval contiguity on both ray families through
`L=30`, reciprocal-factorial bridge ranks, the explicit quartic lower-bound
family, and the elementary upper bound.  These finite checks audit the
implementation; equations (1.2), (2.1), the determinant argument
(3.5)--(3.6), and bounds (4.2)--(4.4) are the uniform proofs.
