# Spencer couplers at active scale: principal-ideal rank and height audit

Date: 2026-11-28

## 0. Verdict

A single normal Spencer coupler

```text
C_M=M(Z,X) partial_X delta^s                       (0.1)
```

can restore the transverse jets, but it cannot generate the full literal
global kernel.  Every output and every spectral translate is divisible by
the same multiplier `M`.  If `M` has exact bidegree `(d,q)`, the multiples
of `M` in the target box `deg_Z<m, deg_X<=B` have exact dimension

```text
(m-d)(B-q+1).                                      (0.2)
```

The global kernel has dimension `d_B=m(B+1)-T`, so every single-Spencer
Toeplitz packet has deficit at least

```text
Delta_M=mq+d(B+1-q)-T.                             (0.3)
```

The normalized contact construction requires

```text
(d+1)(q+1)>=T+r.                                   (0.4)
```

In the previously proved stable range it also requires `d+1>r`.  At the
active powers this forces a principal-ideal deficit of power at least
`7/4+o(1)` for regular power-law choices.  Thus a single multiplier fails
before denominator or norm estimates.

The height audit has a mixed outcome.  In a nearly full multiplier box with
`n=(d+1)(q+1)=N^(9/5+o(1))`, homogeneous contact admits a nonzero primitive
integer multiplier with

```text
log ||M||=O(N^(9/10+o(1)) log N)=o(N).             (0.5)
```

However, forcing the multiplier to have a nonzero prescribed transverse
class is a codimension-`r` avoidance problem.  The unconditional successive-
minimum bound obtained from the augmented confluent-Hermite lattice is only

```text
log ||M||=O(N^(31/20+o(1)) log N),                 (0.6)
```

which is supercritical.  The exact normalized denominator is computable by
Smith normal form, but current general bounds neither prove `exp(o(N))` nor
force a supercritical lower bound.

The codimension-`r` estimate (0.6) applies only to the stronger normalization
of all first `r` gain coefficients.  It is not a necessary transverse-rank
barrier.  A nonzero constant gain `M_X(0,1)` already gives an invertible
triangular action on all `r` transverse jets.  The corrected existence problem
is one-hyperplane escape plus control of its one-dimensional Smith image.
The principal-ideal rank no-go (0.3) is unchanged.

Therefore the surviving direction is necessarily a **multi-multiplier
matrix Spencer coupler**, together with structured Smith/covolume control.

```text
SINGLE_SPENCER_COMMON_FACTOR:                       PROVED
SINGLE_SPENCER_FULL_TOEPLITZ_RANK:                  FALSE
SINGLE_SPENCER_EXACT_RANK_DEFICIT_LOWER_BOUND:      mq+d(B+1-q)-T
ACTIVE_STABLE_RANGE_DEFICIT_POWER:                  7/4
HOMOGENEOUS_CONTACT_INTEGER_HEIGHT:                 exp(o(N))
TRANSVERSE_ACTIVE_NORMALIZED_HEIGHT:                UNRESOLVED
R_NORMALIZED_GAIN_JETS_NECESSARY_FOR_RANK:          FALSE
GENERAL_SUCCESSIVE_MINIMUM_ESCAPE_BOUND:            SUPERCRITICAL
MULTI_MULTIPLIER_MATRIX_SPENCER_REQUIRED:            TRUE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact finite principal-ideal obstruction

Let `M` have nonzero top `Z` and `X` coefficients of degrees `d` and `q`.
Since `Q[Z,X]` is a domain, multiplication by `M` is injective.  A product
`MQ` fits in the global target box exactly when

```text
deg_Z Q<m-d, deg_X Q<=B-q.                         (1.1)
```

There are `(m-d)(B-q+1)` quotient monomials, proving (0.2).  The differential
factor `partial_X delta^sP` changes which quotients occur but cannot remove
the factor `M`.  Spectral translation only changes `Q` to `X^uQ`.

Subtracting (0.2) from `d_B` gives

```text
d_B-(m-d)(B-q+1)
=mq+d(B+1-q)-T.                                    (1.2)
```

This is an upper bound on the output rank even if every possible source,
every allowed translate, and arbitrary rational combinations are used.
Congruence selection, primitive normalization, and saturation preserve the
rational principal ideal and cannot change (1.2).

## 2. Active bidegree optimization

Write regular power-law choices as

```text
d=N^(alpha+o(1)), q=N^(beta+o(1)).                 (2.1)
```

The coefficient-count condition (0.4) gives

```text
alpha+beta>=27/20.                                 (2.2)
```

Ignoring the additional stable-range restriction for a moment, the two
positive boundary-loss terms in (1.2) have powers

```text
6/5+beta, alpha+3/5.                               (2.3)
```

Their maximum is minimized under (2.2) when

```text
alpha=39/40, beta=3/8,
max=63/40.                                         (2.4)
```

Thus even the unconstrained regular interior optimization gives a deficit
power at least `63/40`, above `T`'s power `27/20`.

For the proved augmented-Hermite stable range one needs `d+1>r`, hence
`alpha>=23/20`.  Then (2.3)'s second term has power at least

```text
23/20+3/5=7/4.                                     (2.5)
```

The conclusions remain stronger when `d` or `q` approaches a target
boundary by a fixed proportion: the quotient dimension in (0.2) shrinks.
Formula (1.2), rather than the power shorthand, is the exact statement for
irregular or extremely boundary-adjacent schedules.

## 3. Integer matrix size

Use derivative-normalized contact rows.  For the monomial `Z^iX^b`, their
entries are

```text
h!/(h-i)! b^(h-i).                                 (3.1)
```

For `h<T`, `i<=d`, and `b<=q`, an entry-height bound is

```text
log H_A=O(T log(q+1)+d log(T+1))=O(T log N)        (3.2)
```

throughout the active boxes.  There are `T` contact equations and
`n=(d+1)(q+1)` variables.

An elementary Siegel/Bombieri--Vaaler bound for a nonzero homogeneous
integer solution gives

```text
log ||c||_infty
 <= T/(n-T) (log H_A+O(log n)).                    (3.3)
```

Taking a nearly full box, `n=N^(9/5+o(1))`, yields

```text
T/(n-T)=N^(-9/20+o(1)),
log ||c||=O(N^(9/10+o(1))log N)=o(N),              (3.4)
```

which proves (0.5).  This multiplier may lie in the stronger subspace whose
first `r` transverse jets all vanish; homogeneous Siegel alone does not
certify a useful Spencer coupler.

## 4. Cost of escaping the transverse-zero subspace

Let `Lambda=ker_Z J_T`, of rank `k=n-T`, and let

```text
Lambda_0=Lambda intersect ker L_r.                 (4.1)
```

In the stable range, `Lambda_0` has rank `k-r`.  A transverse-active
multiplier is a lattice vector outside `span_Q Lambda_0`, so its norm is at
least the `(k-r+1)`-st successive-minimum problem for `Lambda`.

The general covolume estimate from (3.2) is

```text
log covol(Lambda)=O(T^2 log N).                    (4.2)
```

Minkowski's second theorem bounds the first vector forced outside a
codimension-`r` subspace by

```text
log lambda_(k-r+1)
 <= O(log covol(Lambda)/r)
 =O(T^2 log N/r).                                  (4.3)
```

At `T=N^(27/20+o(1))` and `r=N^(23/20+o(1))`, this is

```text
O(N^(31/20+o(1))log N),                            (4.4)
```

not `o(N)`.  This is an insufficiency of the available upper bound, not a
lower-bound no-go.

For a prescribed transverse normalization, append `L_r` to `J_T` and use
the Smith normal form of the resulting integer matrix `A`.  If
`UAV=diag(s_i)`, the exact least denominator for right side `b` is

```text
D_min=lcm_i s_i/gcd(s_i,(Ub)_i).                   (4.5)
```

A determinant/Hadamard bound gives only

```text
log D_min=O(T^2 log N),                             (4.6)
```

while `D_min` can be `1` for special matrices.  Hence no universal
subcritical conclusion or supercritical lower bound follows without
exploiting the structured Smith invariants.

## 5. What remains possible

At least two, and in practice a structured family of, contact-`T`
multipliers is required so their finite multiplier ideal is large enough.
For a matrix Spencer packet with multipliers `M_1,...,M_l`, the first cheap
screen is

```text
dim ((M_1,...,M_l) intersect Box_(m,B+1))>=d_B.    (5.1)
```

The decisive certificate remains the actual finite matrix condition

```text
rank_Q Toeplitz(C_1K_1,...,C_lK_l)=d_B.            (5.2)
```

Together with (5.2), one needs a structured simultaneous Smith/covolume
bound proving that enough transverse-active multipliers and their integral
outputs have logarithmic height `o(N)`.  Neither follows from dimension
counting alone.

## 6. Reproduction

Run

```powershell
python computations/check_t4_spencer_active_principal_height.py
```

The checker verifies the exact principal-ideal dimension, finite output
divisibility and rank bound for the explicit Spencer multiplier, the active
power optimization, and all report markers.
