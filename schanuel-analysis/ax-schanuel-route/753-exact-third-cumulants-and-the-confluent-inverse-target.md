# 753. Exact third cumulants and the confluent-inverse target

The connected expansion proposed in Note 752 can be computed exactly without
forming Laurent determinants. This produces exact third-cumulant data through
degree six and shows why generic confluent-Vandermonde norm estimates are too
coarse for the required polynomial chamber.

## 1. Integral polynomialization

Let `P_k(x,y;i,j)` be the normalized Euler column, with

```text
P_0=1,
P_(k+1)=(x partial_x-y partial_y)P_k+(i x-j y)P_k.              (1.1)
```

After substituting `x=a r, y=b/r`, the entry in derivative row `k` is
Laurent, but

```text
r^k P_k(a r,b/r;i,j)                                          (1.2)
```

is an ordinary polynomial in `r`. Multiplying row `k` by `r^k` multiplies
the determinant by `r^binom(M,2)`. Since the original Euler determinant has
cusp valuation `S-T`, the integral polynomial determinant has exact valuation

```text
(S-T)+binom(M,2)=2S.                                           (1.3)
```

Thus the first `q` relative cusp coefficients are obtained by extracting
only degrees `2S,...,2S+q`. When `a=b=1`, the matrix and determinant lie in
`Z[r]`.

## 2. Exact third cumulants

Write `log Q_d(r)=K_(d,1)r+K_(d,2)r^2+K_(d,3)r^3+...`. For
`a=b=1`, exact integer polynomial determinants give:

| `d` | `M_d` | `T_d` | exact `K_(d,3)/T_d` | after adding `1` |
|---:|---:|---:|---:|---:|
| 1 | 3 | 2 | `1/3` | `4/3` |
| 2 | 6 | 11 | `-23/66` | `43/66` |
| 3 | 10 | 35 | `-19/18` | `-1/18` |
| 4 | 15 | 85 | `-1091/612` | `-479/612` |
| 5 | 21 | 175 | `-5683/2250` | `-3433/2250` |
| 6 | 28 | 322 | `-45289/13800` | `-31489/13800` |

Independent high-precision computations at two values of `a`, with `b=1`,
show that the slope of `K_(d,3)/T_d` in `a` is `-1` through degree six. The
exact degree-two and degree-three symbolic determinants prove the same
identity there. The resulting all-degree formula to prove is

```text
K_(d,3)=T_d(B_d-kappa)/b^3,  kappa=ab,                         (2.1)
```

where the last table column is `B_d`. The data are consistent with
`B_d=-d+O(log d)`. Thus the third connected coefficient has size
`T_d O(d)`, not `T_d^2` or `T_d^3`. At `r=s/T_d` its contribution is only
`O(d/T_d^2)=O(d^(-7))`.

## 3. Complex zero diagnostic

For `a=b=1`, exact polynomial construction followed by high-precision
complex-root isolation gives:

| `d` | degree of `Q_d` | nearest `|r|` | `T_d |r|` |
|---:|---:|---:|---:|
| 2 | 14 | `0.3167467187` | `3.484213905` |
| 3 | 50 | `0.2024153281` | `7.084536482` |
| 4 | 130 | `0.1420288976` | `12.07245629` |
| 5 | 280 | `0.1073889980` | `18.79307465` |

The nearest complex zero appears on a scale near `d^(-2)`, not `T_d^(-1)`.
This is computational evidence that the disk needed for the `d^(-4)` cusp
argument lies well inside the analytic domain of `log Q_d`.

## 4. Why a generic inverse bound is insufficient

The leading matrix is a confluent Vandermonde matrix on the equally spaced
nodes `0,b,2b,...,db`, with triangular multiplicities `d+1,d,...,1`.
General inverse estimates of Gautschi and Batenkov involve products of
inverse node separations raised to the complementary multiplicity. Applied
without triangular cancellations, they grow exponentially in `M_d` and
recover only an exponentially small perturbation radius.

If `V_d` is the leading confluent matrix and

```text
A_d(r)=V_d^(-1)(V_d(r)-V_d),                                   (4.1)
```

then the useful expansion is

```text
log Q_d(r)=log det(I+A_d(r))
 =sum_(q>=1)(-1)^(q+1) tr(A_d(r)^q)/q.                         (4.2)
```

The traces must be evaluated after summing the equispaced levels and their
triangular multiplicities. Bounding `V_d^(-1)` first in an absolute norm
destroys the disconnected cancellations seen in Notes 751--752.

## 5. Revised analytic lemma

A sufficient statement is:

```text
TRIANGULAR CONFLUENT TRACE LEMMA.
For |r|<=c/T_d, the connected traces in (4.2) are absolutely summable and

  |log Q_d(r)-(T_d/b)r| <= C/T_d

uniformly in d.                                                 (5.1)
```

It implies the scaled exponential limit and a complex zero-free disk of
radius `c/T_d`, hence the desired real ECT chamber. The exact second and
third cumulants establish its predicted cancellation through order three.

## Machine support

- `tools/compute_triangle_cusp_cumulants_exact.py` implements (1.1)--(1.3),
  extracts exact cumulants, and reproduces the table through degree five by
  default. Degree six is available with a higher runtime.
- `tools/check_triangle_cusp_complex_roots.py` constructs the exact
  `a=b=1` polynomials and reproduces the root table through degree five.

## Status

- `THEOREM`: polynomialization (1.2)--(1.3) is exact.
- `EXACT DATA`: the rational third-cumulant table is exact through degree
  six.
- `CONJECTURAL FORMULA`: (2.1) is symbolically proved through degree three
  and numerically separated in the parameter through degree six.
- `TARGET`: prove the triangular confluent trace lemma (5.1) using explicit
  Hermite interpolation at equally spaced nodes, without taking a generic
  inverse norm.

