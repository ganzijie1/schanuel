# Newton--log minimal approximant and shifted-Popov audit

Date: 2026-11-28

## 0. Verdict

Put `N=floor(s^2/2)` and `L(t)=log(1+t)`.  The exact rational approximant
module is

```text
M_(s,N)^Q={p=(D_0,...,D_(s-1),d) in Q[t]^(s+1):
           sum_(r<s)D_r L^r-d t^s=0 mod t^N}.       (0.1)
```

Use the shift

```text
sigma=(0,...,0,s-1).                                (0.2)
```

Then `rdeg_sigma(p)<s` is exactly the cap

```text
deg D_r<s,       deg d<=0.                          (0.3)
```

The desired certificate is an element of this shifted ball with literal
`d=1` and integral `D_r`.

Exact M-basis updates followed by rational shifted-Popov reduction give a
completely stable degree staircase for `4<=s<=10`.  At every audited prefix
order `k`, if `k=qs+r`, `0<=r<s`, the shifted row degrees are

```text
q+1 (r times), q (s-r times), s-1 (anchor row).     (0.4)
```

Thus the final profile is perfectly balanced.  This is useful structural
information, but it does not control integer height.  The canonical rational
anchor row has enormous primitive height, and for `s=6,8,9,10` it is not even
integral at grade one after rowwise denominator clearing.  Meanwhile the
existing affine LLL scan finds much smaller literal grade-one vectors.

The strict conclusion is:

```text
RATIONAL_SHIFTED_DEGREE_STAIRCASE_S4_TO_S10:       VERIFIED
RATIONAL_POPOV_DEGREE_CONTROLS_INTEGER_HEIGHT:      FALSE
INTEGRAL_GRADE_ONE_FROM_STANDARD_POPOV_THEORY:      NOT_PROVED
DIVIDE_AND_CONQUER_MARKED_CONTENT_RECURRENCE:       OPEN
SCHANUEL_PROVED:                                    FALSE
```

Standard minimal-approximant theory supplies the right divide-and-conquer
skeleton, not the missing arithmetic estimate.  The next object must be a
**marked saturated integral approximant basis** which retains the endpoint
grade and local content through every recursive product.

## 1. Exact module and shift

Let

```text
F_(s,N)=(1,L,...,L^(s-1),-t^s)^t mod t^N.           (1.1)
```

Then (0.1) is the order-`N` left approximant module of the single series
column `F_(s,N)`.  Over `Q[t]` it is free of rank `s+1`; its shifted-Popov
basis is canonical.

The integral object is instead the saturated intersection

```text
M_(s,N)^Z=M_(s,N)^Q intersect Z[t]^(s+1).           (1.2)
```

This distinction matters.  A monic rational Popov pivot can contain large
denominators.  Clearing each basis row separately produces a submodule

```text
M_row^Z subseteq M_(s,N)^Z,                         (1.3)
```

which need not be saturated.  A grade-one vector can be an integral
cancellation of rational combinations of several Popov rows even when the
rowwise-cleared anchor row has grade greater than one.

The dimension of the rational shifted ball follows from the Popov degrees:

```text
sum_i max(0,s-delta_i)=s^2+1-N.                    (1.4)
```

This agrees exactly with `s^2+1` coefficient variables minus `N` moment
conditions.  Therefore the Popov computation captures the full rational
solution space and does not lose the anchor by a dimension error.

## 2. Degree staircase

For even `s=2a`, the final shifted degrees are

```text
(a,...,a,s-1).                                      (2.1)
```

For odd `s=2a+1`, they are

```text
(a+1 repeated a times, a repeated a+1 times, s-1). (2.2)
```

In both cases

```text
sum_i delta_i-sum_i sigma_i=N,                      (2.3)
```

the determinant-degree identity for an order basis.  The endpoint row never
receives a pivot increment: its initial shift `s-1` keeps it behind the `s`
logarithmic rows while the `N` increments are distributed round-robin among
them.

The same rule (0.4) was checked at recursively halved prefix orders.  It is
exactly the degree information a PM-Basis divide-and-conquer algorithm would
propagate.  It does **not** yet exhibit a special arithmetic recurrence: the
balanced profile is compatible with generic field-valued order-basis
reduction.

## 3. Arithmetic output for `s=4,...,10`

Normalize the rational shifted-Popov basis to monic pivots.  For its anchor
row, clear all coefficient denominators and divide by the integer content.
Write `g_P` for the resulting endpoint grade and `H_P` for the maximum
primitive coefficient.  Exact arithmetic gives:

| `s` | `N` | logarithmic degree profile | `g_P` | `H_P` | `log(H_P)/s^2` | existing literal LLL height |
|---:|---:|:---|---:|---:|---:|---:|
| 4 | 8 | `2^4;3` | 1 | 78,120 | 0.704125 | 4 |
| 5 | 12 | `3^2,2^3;4` | 1 | 145,938,870 | 0.751948 | 13 |
| 6 | 18 | `3^6;5` | 2 | 39,558,530,072,250 | 0.869689 | 638 |
| 7 | 24 | `4^3,3^4;6` | 1 | 3,824,435,700,957,619,440 | 0.873223 | 2,845 |
| 8 | 32 | `4^8;7` | 81 | 5,735,096,089,408,552,576,428,919,200 | 0.998694 | 172,930 |
| 9 | 40 | `5^4,4^5;8` | 864 | 415,092,529,439,733,783,559,258,114,976,998,800 | 1.012516 | 5,936,162 |
| 10 | 50 | `5^10;9` | 35,831,808 | 14,967,286,577,422,704,980,939,517,253,851,863,986,427,035,962,600 | 1.132300 | 520,084,918 |

Here `a^b` means degree `a` repeated `b` times; the value after the semicolon
is the anchor-row degree.  The last column is in literal ordinary-jet
coordinates.  The integral binomial transform between those coordinates and
Newton--log coordinates costs only `O(s)` in logarithmic height, so it cannot
explain the displayed quadratic-scale gap.

Two distinct failures are visible.

1. For `s=6,8,9,10`, the canonical Popov anchor row clears to grade
   `g_P>1`.  Rational Popov normalization has forgotten saturation at the
   marked coordinate.
2. Even when `g_P=1`, the canonical degree-minimal row can be vastly taller
   than another grade-one vector in the same shifted ball.  Popov
   canonicity minimizes shifted degree, not Archimedean coefficient norm.

Therefore selecting the anchor pivot row is not the desired construction.

## 4. What the published algorithms do and do not imply

Jeannerod--Neiger--Schost--Villard compute arbitrary-shift interpolation
bases in Popov form using a divide-and-conquer reduction, with complexity
measured in field operations.  Jeannerod--Neiger--Villard similarly compute
canonical approximant bases, using partial linearization to balance degrees.
Their theorems justify the degree profile, predictable-degree property, and
recursive factorization used here.

They do not state an integer coefficient-height bound.  Over `Q`, division
by a pivot discrepancy is a unit-cost field operation.  Arithmetically it can
introduce the denominator later seen as `g_P` or as a large primitive
coefficient.  Output size in number of field elements is not bit height.

Primary sources:

- C.-P. Jeannerod, V. Neiger, E. Schost and G. Villard, *Fast Computation of
  Minimal Interpolation Bases in Popov Form for Arbitrary Shifts*,
  <https://arxiv.org/abs/1602.00651>.
- C.-P. Jeannerod, V. Neiger and G. Villard, *Fast computation of
  approximant bases in canonical form*,
  <https://arxiv.org/abs/1801.04553>.

Fraction-free execution alone does not solve the issue.  It can postpone
division and expose contents, but the primitive normalization still depends
on determinantal/Fitting ideals.  A large intermediate common factor is a
gain only if it survives in the marked grade-one quotient.

## 5. The viable divide-and-conquer target

At a split `N=N_1+N_2`, PM-Basis first computes `P_1` for order `N_1`, forms
the residual series, computes `P_2` for order `N_2`, and returns

```text
P=P_2 P_1.                                          (5.1)
```

Over `Q[t]`, (5.1) propagates (0.4).  The arithmetic version must attach to
each factor:

```text
- its local row-content/Fitting ideals at every prime;
- the image ideal of the constant endpoint coordinate;
- an Archimedean norm after primitive saturation.
```

The missing recurrence must show that marked contents cancel the coefficient
growth across the split while the endpoint image ideal remains `Z`.  Merely
clearing `P_1` and `P_2` separately can multiply their anchor grades and
recreate quadratic height.

A precise target is:

```text
Marked saturated PM recurrence.

For every recursive split, compute the saturation of the capped integral
approximant lattice and a grade-one representative, with

  log ||representative|| <= O(s^(3/2) polylog s)

after the local content gains are combined globally.               (5.2)
```

The exponent in (5.2) is a target, not a proved bound.  The computation here
shows why the recurrence must optimize inside the entire capped affine
lattice rather than follow the single canonical Popov anchor row.

## 6. Reproduction

Run

```text
python computations/check_t4_h3_newton_log_shifted_popov.py
```

The checker uses exact rational arithmetic and constant-size polynomial
matrices.  It verifies the modular relations, shifted-Popov conditions,
degree sums, capped dimensions, dyadic prefix staircases, anchor grades, and
primitive heights for `4<=s<=10`.

