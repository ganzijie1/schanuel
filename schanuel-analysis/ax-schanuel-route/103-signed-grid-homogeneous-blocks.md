# Homogeneous interpolation on the signed spectral grid

## 1. Orbit columns after spectral centering

Use the centered gauge of note 102.  For a source label set

```text
e=i-j,       d=i+j,       lambda=az+b/z.          (1.1)
```

Pair the centered spectral node `(a,b)` with `(-a,-b)`.  For
`epsilon in {+1,-1}`, the corresponding `S`-eigenvector has generating
series

```text
F_epsilon(t,z)
 =z^e(1+t)^d
  (exp(t lambda)+epsilon*(-1)^e exp(-t lambda)). (1.2)
```

For nonfixed orbits this is a source basis change with determinant a power of
two.  At the fixed node `(0,0)`, the column already has eigenvalue
`(-1)^e`.

## 2. Exact block entry formula

### THEOREM 2.1 -- SIGNED-GRID HOMOGENEOUS FORMULA

For a nonfixed orbit, the coefficient of `t^q z^n` in (1.2) is zero unless

```text
(-1)^n=epsilon.                                   (2.1)
```

When (2.1) holds, it equals

```text
2 sum_h binom(d,h) a^(m-r)b^r/((m-r)!r!),        (2.2)
m=q-h,       r=(e+m-n)/2,                        (2.3)
```

where the sum is over `0<=h<=d` for which `m>=0` and `r` is an integer in
`[0,m]`.

### Proof

Expand `(1+t)^d` and the two exponentials.  The degree-`m` exponential term
has multiplier

```text
1+epsilon*(-1)^(e+m),                             (2.4)
```

so it survives exactly when `(-1)^(e+m)=epsilon`.  Expanding

```text
(az+b/z)^m=sum_r binom(m,r)a^(m-r)b^r z^(m-2r)  (2.5)
```

gives `n=e+m-2r`, hence (2.1)--(2.3).

## 3. Interpolation meaning

For fixed `(q,n,e,d)`, equation (2.2) is a linear combination of homogeneous
divided monomials

```text
a^u b^v/(u!v!),       u+v in {q-d,...,q}.         (3.1)
```

on the centrally symmetric integer grid

```text
{-L,...,L}^2/{(a,b)~(-a,-b)}.                    (3.2)
```

The even and odd terminal rows are consecutive after replacing `n` by
`n/2` or `(n-1)/2`.  Thus each determinant in Reduction 4.1 of note 102 is
a uniform lacunary Hermite--Birkhoff determinant on the signed grid, with
the lacunae controlled exactly by the amplitude interval `0<=h<=d`.

The fixed orbit `(0,0)` contributes only `m=0`, hence only orders `q<=d`.
It disappears from the high terminal symbol and accounts for part of the
boundary shift in the quota-comb base `s_L`.

## 4. Refined unpointed target

### SUPERSEDED TARGET SIGNED-GRID-BIRKHOFF-REGULARITY

Order the orbit columns by `|a|+|b|`, the amplitude columns by boundary
depth, and the block rows by the consecutive half-weight.  Prove that the
matrix (2.2) admits elimination to a product of univariate confluent
Vandermonde matrices, with no zero diagonal block.

Equivalently, construct a blow-up of the signed-grid derivative incidence
set whose monomial lower set is the Krawtchouk quota comb.  Crainic's
rectangular reduction from note 101 then proves regularity of each induced
univariate scheme.

This target contains no analytic exponential functions: after centering and
parity splitting, the remaining finite-source problem is an explicit
rational polynomial interpolation determinant.

Notes 104--106 show that this formulation hides both the Newton amplitude
valuation and the essential finite-box Hahn recurrence.  It is retained as
the first polynomial reduction, but the active targets are the Hahn jet and
amplitude--Ferrers statements in notes 114--116.
