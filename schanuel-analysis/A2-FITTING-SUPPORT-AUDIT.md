# Exact modular audit of the A=2 Plucker-chart support

## 1. Two chart determinants as polynomials

For `A=2`, choose one 211-minor basis at `q=2` and another at `q=-1`.
Every entry of either 211 by 211 coefficient matrix has `q`-degree at most
12. `computations/a2_plucker_chart_gcd.py` reconstructs those entry
polynomials over `F_p`, `p=1000003`, evaluates each determinant at all points
needed by the degree bound 1266, and interpolates the determinant exactly.

The two chart determinants have degrees

```text
chart selected at q= 2: 531,
chart selected at q=-1: 543.
```

Their polynomial gcd is

```text
q^240 (q-1)^214 (q^2+1)^5                         (1)
```

up to a nonzero scalar in `F_p`.

Thus finite integer sampling had missed a common quadratic chart factor.

## 2. The quadratic factor is not intrinsic

Because `p=1000003` is 3 modulo 4, `q^2+1` is irreducible over `F_p`.
`computations/a2_quadratic_spectral_audit.py` works directly over

```text
F_(p^2) = F_p[q]/(q^2+1)
```

by representing coefficients as pairs `a+bq`. It scans the complete family
of orbit maximal minors and obtains

```text
base-field encoded rank: 422,
extension-field rank:     211,
flag-space rank:          211.
```

Therefore the full coefficient map is surjective at `q^2=-1`. Some third
Plucker chart is nonzero there, so the quadratic factor in (1) is an artifact
of the first two charts and is absent from the gcd of all chart determinants.

## 3. What is now exact and what remains open

The following statements are exact over the indicated finite field:

- two explicitly selected charts have the displayed polynomial gcd in (1);
- their extra common quadratic factor is removed by the complete Plucker
  family over the quadratic extension;
- `q=0,1` remain rank-deficient and hence are genuine support points.

It is not yet proved that no other irreducible polynomial occurs in the gcd
of all chart determinants. Nor has the modular result been lifted to
`Z[q]`. The appropriate general theorem remains

```text
Fitt_0(coker Phi_A)[1/(q(q-1) Euler)] = (1).
```

The audit does show why proving this chartwise is essential: even two large
charts can share a nonstructural irreducible factor which disappears only
after the full Plucker cover is used.

A subsequent local computation of all 18564 charts determines the complete
order at `q=0` as 232, with Smith exponents
`0^85,1^53,2^53,3^10,4^8,5,6`. Hence eight of the two-chart common powers
`q^240` also disappear in the full cover. See
`LOCAL-FITTING-SMITH-BUDGET.md`.
