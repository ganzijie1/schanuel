# T4 interior six-term A=8 and sign optimization audit

Date: 2026-11-27

## 0. Verdict

For the Schanuel target `b=3`, the dominant interior coefficient in

```text
P= A X^p+bX^q+s0 X^v0+s1 X^v1+s2 X^v2+s3 X^v3
```

only has to satisfy `A>4+b=7`.  Requiring `A` to be a positive
`{2,3}`-unit makes

```text
A=8
```

the exact smallest choice.  The earlier `A=32` was needed for one formula
that covered four fibers simultaneously; it is not optimal at the single
target fiber.

The sixteen vertex-sign choices reduce, for constant terms and the two
circuit characters, to four pairs

```text
alpha=s0*s1*s2 in {+1,-1},
epsilon=s3       in {+1,-1}.                            (0.1)
```

At `A=8,b=3`, exact rational interval arithmetic classifies them as follows.

| `(alpha,epsilon)` | Hessian signature |
|---|---|
| `(+1,-1)` | positive definite |
| `(-1,+1)` | negative definite |
| `(-1,-1)` | indefinite |
| `(+1,+1)` | indefinite |

Thus the original vertex signs `(-1,-1,+1,-1)` already select the unique
positive orbit.  Its label-Hessian eigenvalues improve to

```text
lambda_min = 8.00113055367e-5,
lambda_max = 1.13404470640e-1,                          (0.2)
sqrt(det H_label) = 3.0122483e-3.                       (0.3)
```

This is a substantial constant improvement over `A=32`, but it does not
reach the CommonRoy critical normalization.  After the unavoidable circuit
index seven, even the generous determinant-based upper bound is

```text
sqrt(det H_label)/7 = 4.3032119e-4 < 1.                 (0.4)
```

The checker also exhausts the declared finite range

```text
A=2^i 3^j>7,       0<=i<=12, 0<=j<=8,                 (0.5)
```

containing 112 distinct values through `26873856`.  In this range the same
sign orbit is the only SPD orbit, `A=8` has the largest certified determinant,
and every index-seven normalized determinant upper bound is strictly below
one.  No primitive discriminant in any of the four circuit-sign orbits is
`{2,3}`-smooth.

Consequently

```text
MINIMUM_DOMINANT_23_UNIT_A: 8
UNIQUE_SPD_VERTEX_SIGN_ORBIT: (alpha,epsilon)=(1,-1)
A8_REACHES_INDEX7_CRITICAL_NORMALIZATION: FALSE
FINITE_23_UNIT_RANGE_INDEX7_STRICT_GAIN: NONE
THETA_ROY_ATTACHMENT: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Closed constant-term formula

Let `n_i` be the multiplicity of vertex term `v_i` and let `j` be the
multiplicity of the `q` term in a constant term after division by `AX^p`.
The affine relation lattice forces, for unique `k,j>=0`,

```text
(n0,n1,n2,n3,j)=(k,k,k,j+4k,j),
n=7k+2j.                                                (1.1)
```

Hence

```text
CT(F^n)=sum_(7k+2j=n)
 n!/[k!^3 (j+4k)! j!] alpha^k (epsilon b)^j.            (1.2)
```

This proves directly that all sixteen sign choices depend only on (0.1),
and that each of the four pairs represents four vertex-sign choices.  It
also replaces the growing convolution dictionary by a one-dimensional exact
sum, so the certification uses negligible memory.

For `u=log A,v=log b`, the Hessian partial sums through order `N` are

```text
H_uu = sum (-1)^(n+1) n CT(F^n)/A^n,
H_uv = sum (-1)^n     CT(j F^n)/A^n,
H_vv = sum (-1)^(n+1) CT(j^2 F^n)/(n A^n).             (1.3)
```

Every entrywise remainder is bounded by

```text
E_N=r^(N+1)((N+1)-Nr)/(1-r)^2,       r=7/A.             (1.4)
```

At `A=8`, the checker takes `N=200`; all quantities in (1.2)--(1.4) are
rational.  It proves positive or negative definiteness by diagonal and
determinant interval inequalities and proves indefiniteness by a strictly
negative determinant interval.  The decimal eigenvalues in (0.2) are only
descriptions of the exactly certified positive matrix.

## 2. Comparison with A=32

For the unique SPD orbit the two target choices give

| `A` | `lambda_min` | `lambda_max` | `sqrt(det)/7` |
|---:|---:|---:|---:|
| 8 | `8.00113e-5` | `1.13404e-1` | `4.30321e-4` |
| 32 | `7.67472e-9` | `9.00751e-3` | `1.18778e-6` |

Thus decreasing the dominant coefficient to its zero-free minimum improves
the least eigenvalue by a factor about `10425` and the determinant-normalized
upper bound by a factor about `362`.  These are real improvements.  They do
not alter the direction of the terminal inequality: both bounds remain
strictly below one before boundary, Gauss--Manin, coefficient-height or
evaluation-angle losses are charged.

The stronger least-eigenvalue comparison is even smaller:

```text
lambda_min/7 = 1.14301865e-5.                           (2.1)
```

Equation (0.4), rather than (2.1), is used for the no-go because it is the
more favorable upper bound allowed by the determinant identity under
integral coordinate changes.

## 3. Discriminants and arithmetic height

For the SPD orbit at `A=8,b=3`, the primitive toric discriminant is

```text
Delta_8=874628343=3^2*97180927,
log Delta_8=20.5893096032....                           (3.1)
```

The coefficient height falls from `log 32` to

```text
h_coeff=log 8=3 log 2.                                  (3.2)
```

For all four circuit-sign pairs the primitive discriminants at `A=8` have
absolute values and factorizations

```text
(-1,-1): 874628343 = 3^2*97180927,
(-1,+1): 944095369 = 7*83*1249*1301,
(+1,-1): 295067017 = 7*19*2218549,
(+1,+1): 273935607 = 3*11*83*103*971.                  (3.3)
```

Here the pair labels the signs in the two Gale circuit equations; the SPD
vertex orbit maps to `(-1,-1)`.  Every orbit has an auxiliary prime.  The
finite enumeration (0.5) strips powers of 2 and 3 by exact integer division
and finds neither a zero discriminant nor a `{2,3}`-smooth discriminant.
This is a finite-range theorem, not an all-exponent theorem.

## 4. Strict finite-range normalized no-go

For every SPD matrix `H` and nonsingular integral coordinate change `S`,

```text
lambda_min(S^T H S)<=|det S| sqrt(det H).               (4.1)
```

The circuit comparison after the same change has index `7|det S|`.  Thus an
index-charged return obeys

```text
lambda_min/C_return^2 <=sqrt(det H)/7.                  (4.2)
```

For every SPD case in (0.5), exact determinant intervals and the elementary
bounds `log2<1`, `log3<2` prove the right side of (4.2) is below one.  The
`A=8` lower determinant interval is strictly larger than the upper interval
for every other enumerated `A`; therefore it is the strongest candidate in
the declared range.  Equation (0.4) is its numerical value.

This result rules out only the current Mahler Hessian under the ordinary
index-seven comparison contract.  It does not rule out a new arithmetic
height with a different canonical all-place normalization.  Such a height
would still have to satisfy the ITR interface from the preceding budget
audit.

## 5. Updated ITR and theta budget

The optimization changes constants but no Roy exponent.  With

```text
rho=33/50,       u=27/20,
```

fixed per-level coefficient, circuit and discriminant charges remain
`N^(rho+o(1))`.  Conditional on the family-specific Gauss--Manin estimate
`Delta_8^(O(k))` at order `k`, the cumulative wedge charge remains

```text
N^(2rho+o(1))=N^(33/25+o(1))=o(N^u),
u-2rho=3/100.                                           (5.1)
```

The smaller `log Delta_8` improves the constant in (5.1), not its narrow
power margin.  Charging all `N^(6/5)` curve blocks is still supercritical.

The optimized candidate therefore strengthens the numerical inputs to
`ITR2`--`ITR4`, but it still does not supply:

```text
ITR1  two integral weight-three global classes;
ITR3  an all-place height identified with the Hessian;
ITR5  independent saturated theta prefix symbols;
ITR7  the exact map/evaluation identity on C_N^cert;
ITR8  normalized period separation after every charge;
ITR9  a positive N^u product-formula margin.
```

In particular, the formal order-seven appearance of the second constant-term
direction is not seven units of simulated multiplicity.

## 6. Status and reproduction

```text
DOMINANCE_CONDITION_AT_B3: A>7
DECLARED_23_UNIT_ENUMERATION_SIZE: 112
DECLARED_23_UNIT_ENUMERATION_MAX_A: 26873856
ALL_16_VERTEX_SIGNS_REDUCE_TO_4_CT_ORBITS: TRUE
A8_UNIQUE_SPD_CT_ORBIT: TRUE
A8_LABEL_LAMBDA_MIN: 8.00113055367e-5
A8_INDEX7_DETERMINANT_UPPER: 4.3032119e-4
A8_PRIMITIVE_DISCRIMINANT: 874628343
DECLARED_RANGE_A8_CERTIFIED_DETERMINANT_MAXIMUM: TRUE
DECLARED_RANGE_23_SMOOTH_DISCRIMINANT: NONE
DECLARED_RANGE_INDEX7_STRICT_GAIN: NONE
INTERIOR_SIXTERM_THETA_COMMONROY_BRIDGE: OPEN
SCHANUEL_PROVED: FALSE
```

Run

```powershell
python computations/check_t4_sixterm_interior_a8_sign_optimization.py
```

The checker proves the closed constant-term formula against the original
recurrence, classifies all four sign orbits by exact interval arithmetic,
enumerates (0.5), verifies the discriminants and arithmetic costs, compares
`A=8` with `A=32`, and checks the strict finite-range normalized no-go.
