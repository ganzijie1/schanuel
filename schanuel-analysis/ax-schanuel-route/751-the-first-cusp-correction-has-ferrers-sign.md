# 751. The first cusp correction has the Ferrers sign

The qualitative leading term of Note 748 can be sharpened by one order.
The first correction has a closed form, is independent of `log 2`, and is
nonnegative for every Ferrers shape. For complete triangles it also reveals
the natural `D^(-4)` cusp scale.

## 1. First relative coefficient

Retain the row lengths and notation of Note 748 and put

```text
a=log 2,  b=log 3,
R_Lambda=sum_(j<k) m_j m_k (m_j-m_k)/(k-j).                    (1.1)
```

For the normalized `u`-Wronskian, with `r=1/u`, direct first-order
confluent-Vandermonde expansion gives

```text
Wr_u(f_Lambda)/product f_(i,j)
 = C_Lambda r^(2S)
   (1+(R_Lambda/b)r+O(r^2)).                                   (1.2)
```

There is no term proportional to `a` in the relative coefficient of `r`.
One way to see the cancellation is to apply the unimodular forward
difference of Note 749 inside every row and expand the recurrence

```text
P_(q+1)=dP_q/du+(b j-a i/u^2)P_q.                              (1.3)
```

The order-`r` trace of the resulting confluent Vandermonde perturbation is
a sum over pairs of spectral blocks. The pair `(j,k)` contributes

```text
m_j m_k (m_j-m_k)/(b(k-j)),                                    (1.4)
```

which proves (1.1)--(1.2) after summation. Terms from the next coefficient
of `exp(ai/u)` cancel in the trace; dependence on `a` begins at relative
order `r^2`.

For a Ferrers shape, `j<k` implies `m_j>=m_k`, so every summand in (1.1) is
nonnegative. Thus the first correction reinforces the leading sign; the
first possible sign obstruction occurs at a later coefficient.

## 2. Complete triangles

For the degree-`d` triangle,

```text
m_j=d+1-j,  0<=j<=d.
```

Hence `m_j-m_k=k-j`, and (1.1) collapses to

```text
R_d=sum_(j<k)m_jm_k=T_d,
M_d=binom(d+2,2),
S_d=binom(d+2,3),
T_d=binom(M_d,2)-S_d.                                          (2.1)
```

In particular,

```text
T_d=d^4/8+O(d^3).                                              (2.2)
```

The normalized determinant therefore begins

```text
1+(T_d/log 3)r+O(r^2).                                        (2.3)
```

This does not yet prove a zero-free disk of radius `c d^(-4)`: all later
coefficients must be bounded simultaneously. It does show that `d^(-4)` is
the first scale visible in the exact perturbation series and supplies the
correct normalization for the remaining majorant problem.

## 3. Revised quantitative target

Write the normalized finite polynomial as

```text
Q_Lambda(r)=1+(R_Lambda/b)r+sum_(nu>=2)c_nu(Lambda)r^nu.        (3.1)
```

It is enough to prove, for the RTAI shapes of degree at most `D`, a bound of
the form

```text
sum_(nu>=2)|c_nu(Lambda)| r^nu
 < 1+(R_Lambda/b)r                                             (3.2)
```

throughout `0<r<cD^(-A)`. A coefficient majorant

```text
|c_nu(Lambda)| <= (C D^A)^nu/nu!                              (3.3)
```

would suffice. Formula (1.1) forces `A>=4` for a uniform triangle estimate
of this exponential-majorant type. Establishing (3.3), or a sharper
structured substitute, is the current analytic gate.

## Machine check

`tools/check_first_cusp_correction.py` constructs the exact normalized
Euler-Wronskian polynomial and verifies (1.1) for every integer partition
of total size at most eight. It also verifies the triangle specialization
through degree three. This is a regression of the formal identity, not the
uniform majorant (3.3).

## Status

- `THEOREM`: the first relative correction is (1.1)--(1.2).
- `COROLLARY`: it is nonnegative for every Ferrers shape and equals
  `T_d/log 3` for the complete degree-`d` triangle.
- `SCALE`: the first exact perturbative scale for triangles is `D^(-4)`.
- `TARGET`: uniformly majorize all coefficients from relative order two
  onward and thereby prove a polynomial cusp radius.

