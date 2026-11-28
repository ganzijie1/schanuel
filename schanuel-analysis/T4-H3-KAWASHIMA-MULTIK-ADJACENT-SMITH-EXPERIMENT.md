# Kawashima multi-k and adjacent-n Smith experiment

Date: 2026-11-28

This is a finite exact experiment based on Kawashima, *Pade approximations
for products of functions*, arXiv:2511.10057, Proposition 3.8 and Corollary
3.9.  It is candidate evidence, not an asymptotic theorem.

```text
SAME_N_ALL_K_BOUNDARY_TRIANGULAR:                     PROVED
ADJACENT_N_ENDPOINT_GRADE_IDEAL_S3_TO_S10:           EXACT
GRADE_ONE_FOR_EVERY_S3_TO_S10:                       FALSE
GRADE_ONE_AT_S_3_4_5_6_8:                            TRUE
RESIDUAL_SMITH_OBSTRUCTION_S_7_9_10:                 5,21,7
VISIBLE_HEIGHTS_ARE_CERTIFIED_UPPER_BOUNDS:           TRUE
VISIBLE_HEIGHTS_ARE_GLOBAL_MINIMA:                    NOT_CLAIMED
UNIFORM_ASYMPTOTIC_GRADE_ONE_OR_HEIGHT_BOUND:         OPEN
```

## 1. Legal boundary cancellation

Write `q=n+1`, and use Corollary 3.9 with `m=1`, `r=s`, and
`1<=k<=s`.  Its weight is

```text
(q,...,q,q-1,...,q-1),
```

with `k` copies of `q`.  After multiplication by `t^(s-q)`, every
coefficient polynomial has degree at most `s`, and the remainder order is

```text
rho(s,q,k)=sq+k-1+s-q.                                  (1.1)
```

The degree-`s` coefficients form boundary channels

```text
b_0 t^s + b_1 t^s log(1+t)+...+b_(s-1)t^s log^(s-1)(1+t).
```

Only `b_0` is a legal Newton--log anchor.  The experiment therefore imposes
`b_1=...=b_(s-1)=0` exactly before taking the integer lattice.  Each input
row is retained only when `rho(s,q,k)>=floor(s^2/2)`.

For fixed `q`, the boundary vector of row `k` is supported in positions
`0,...,k-1`, with a nonzero entry in position `k-1`.  Thus the boundary
matrix is triangular.  Back substitution forces the coefficients of rows
`s,s-1,...,2` to vanish; the legal constant-combination space is precisely
the `k=1` line.  Multiple `k` at one `n` cannot improve its endpoint grade.

The nontrivial experiment uses

```text
q0=floor(s/2),       q in {q0-1,q0,q0+1} intersect [1,s],   (1.2)
```

and filters rows by (1.1).  Hence no row with insufficient order enters the
Smith computation.

## 2. Exact endpoint ideal

Let `W` be the rational space of low-degree coefficient vectors plus the
legal endpoint after the boundary constraints.  The integral certificate
lattice is the saturated lattice

```text
L = W intersect Z^(s^2+1).
```

Primitive integer equations `C x=0` are computed for `W`.  Writing
`C=(C_0 | c)` with the last coordinate the endpoint, its grade ideal is

```text
{d in Z : -c d belongs to C_0 Z^(s^2)} = g_s Z,

g_s = [Z^m : im(C_0)] / [Z^m : im(C_0,c)].             (2.1)
```

Both indices in (2.1) are obtained from exact integer Hermite normal forms.
This is the endpoint ideal of the full rational span, not merely the gcd of
the initially cleared row grades.

| `s` | fixed-`n` grade | legal adjacent rows | rational dimension | adjacent grade ideal | gcd of visible `k=1` grades |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 6 | 3 | **1** | 1 |
| 4 | 3 | 11 | 6 | **1** | 1 |
| 5 | 3 | 12 | 6 | **1** | 1 |
| 6 | 40 | 16 | 9 | **1** | 5 |
| 7 | 80 | 16 | 8 | **5** | 5 |
| 8 | 25,515 | 21 | 12 | **1** | 5,103 |
| 9 | 25,515 | 20 | 10 | **21** | 5,103 |
| 10 | 9,029,615,616 | 26 | 15 | **7** | 448 |

Two conclusions are exact at these sizes.

1. Cross-`n`, multi-`k` cancellation is genuinely stronger than combining
   the individually legal `k=1` rows.  At `s=6` and `s=8`, for example, the
   full saturated ideal is `Z`, while the visible `k=1` gcd is respectively
   `5` and `5103`.
2. The three-layer packet is not uniformly grade one: exact residual Smith
   factors remain at `s=7,9,10`.

## 3. Short representatives found

For `s<=8`, an exact HNF transform first constructs a point at the minimal
grade `g_s`.  LLL and exact nearest-plane/line reduction then shorten only by
homogeneous integral kernel vectors.  The final point is checked against all
integer equations.  Therefore the following are valid heights, but only
upper bounds for the minimum height in that affine fiber.

| `s` | exact grade `g_s` | smallest height found |
|---:|---:|---:|
| 3 | 1 | 1 |
| 4 | 1 | 12 |
| 5 | 1 | 210 |
| 6 | 1 | 1,680 |
| 7 | 5 | 244,625 |
| 8 | 1 | 223,092,870 |
| 9 | 21 | not optimized |
| 10 | 7 | not optimized |

The height search for `s=9,10` was deliberately stopped once it became much
more expensive than the Smith calculation.  This does not affect the exact
grade ideals in the preceding table.

## 4. Interpretation

The finite evidence isolates two separate tasks.

* Adjacent-`n` packets can remove large denominator factors invisible to the
  individual `k=1` rows.  This is a real Bezout mechanism and should not be
  discarded.
* A fixed radius-one packet does not remove every local Smith factor.  Any
  proposed uniform construction needs either a wider/adaptive `n` packet, a
  structural prime-by-prime cancellation theorem, or an additional integral
  operation.  None of those follows from Proposition 3.8 or Corollary 3.9.

No trend in this finite table proves `g_s=1` or `log H_s=o(s^2)` for growing
`s`.

## 5. Reproduction

```powershell
python computations/check_t4_h3_kawashima_multik_smith.py
```

The checker uses exact rational partial fractions and exact integer HNF.  Its
default grade computation covers `s=3,...,10`; short-vector optimization is
restricted to `s<=8`.
