# Spencer normal gain needs one unit coefficient, not r normalized jets

Date: 2026-11-28

## 0. Verdict

Let

```text
Y=M partial_X delta^s P,
M(Z,e^Z)=O(Z^T),
a(Z)=e^Z M_X(Z,e^Z).
```

For `r<=T`, recovering the first `r` transverse jets does **not** require
`a(Z)=1+O(Z^r)`.  It is necessary and sufficient that

```text
a(0)=M_X(0,1) != 0.                                (0.1)
```

Indeed multiplication by `a` on `Q[Z]/(Z^r)` is lower triangular with
diagonal `a(0)`, hence determinant `a(0)^r`.  Therefore the active linear
existence screen has `T+1`, not `T+r`, rows.  Normalizing all `r` coefficients
was a sufficient convenience, not a necessary rank condition.

For an integral multiplier, `a(0)` is already an integer.  No division is
needed to obtain integral outputs or rational transverse rank.  Its power
`a(0)^r` may contribute to the finite Smith index, so coefficient height and
Smith content must still be audited.

```text
TRANSVERSE_RANK_REQUIRES_R_NORMALIZED_GAIN_JETS:     FALSE
TRANSVERSE_RANK_REQUIRES_NONZERO_CONSTANT_GAIN:      TRUE
TRANSVERSE_CONVOLUTION_DETERMINANT:                  a0^r
MINIMUM_LINEAR_EXISTENCE_ROW_COUNT:                  T+1
INTEGRAL_OUTPUT_REQUIRES_DIVISION_BY_a0:             FALSE
ACTIVE_GAIN_SMITH_INDEX_CONTROL:                     OPEN
SINGLE_MULTIPLIER_PRINCIPAL_IDEAL_NOGO_REMAINS:      TRUE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact transverse calculation

Put `Q=partial_X delta^s P`.  Along the exponential curve,

```text
e^Z partial_X(MQ)
 =a(Z) Q(Z,e^Z)+M(Z,e^Z)e^Z partial_XQ(Z,e^Z).      (1.1)
```

The second term is zero modulo `Z^r` because `r<=T`.  Write
`a(Z)=sum_(j<r) a_j Z^j` and `q(Z)=sum_(j<r)q_j Z^j`.  The coefficient map
`q -> aq mod Z^r` has matrix

```text
[a0  0   0  ...]
[a1  a0  0  ...]
[a2  a1  a0 ...]
[...             ],                                (1.2)
```

so its determinant is `a0^r`.  This proves (0.1).

## 2. Correct augmented contact certificate

Let `J_T` be the `T` contact rows on the bidegree `(d,q)` coefficient box and
let `L_0(M)=M_X(0,1)`.  A transverse-active contact multiplier exists exactly
when

```text
rank [J_T;L_0]=T+1.                                (2.1)
```

Thus at least `T+1` coefficients are needed.  The earlier augmented system
with `T+r` rows constructs the stronger normalization
`a(Z)=1+O(Z^r)` but is unnecessary for rank.

The stable Hermite interpolation argument specialized to one normal row gives
the sufficient box condition

```text
d>=1,
T<=d(q+1)+1.                                       (2.2)
```

The active near-full multiplier box easily passes this dimension screen.

## 3. What remains

This correction removes the codimension-`r` avoidance estimate
`O(T^2/r)` as a necessary height barrier.  It does not solve the single-factor
rank deficit: all outputs of one `M` remain in the principal ideal `(M)`.
The next construction still needs several contact multipliers, but each only
has to satisfy the open condition `M_X(0,1)!=0` when used for transverse
recovery.

For a primitive integral `M`, rational rank costs only `a0!=0`.  A primitive
integral spanning theorem must additionally control the Smith contribution of
the triangular block, including `r log|a0|`, together with the multiplier
ideal's finite-boundary index.  This is the corrected arithmetic gate.

## 4. Reproduction

Run

```powershell
python computations/check_t4_spencer_unit_normal_gain.py
```

The checker verifies the Toeplitz determinant symbolically, the small
contact-5 multiplier, the augmented rank count, and all status markers.

