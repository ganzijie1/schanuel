# Linear multi-auxiliary Roy exterior provider audit

Date: 2026-11-28

## 0. Verdict

The scalar rank-one obstruction for one auxiliary polynomial does not prevent
a raw higher-rank Roy exterior. The affine-fibre box theorem supplies, in one
coefficient lattice and for one common set of Roy rows, a family

```text
P_1,...,P_q,  q=N^(9/5+o(1))-O(N^(17/10+o(1))),
```

of linearly independent integral polynomials, every one satisfying every
declared scalar Roy bound. Let `E_N` be the complete raw Roy sampling map.
The proved exponential-polynomial Chebyshev theorem makes `E_N` injective.
Consequently, for any `r<=q`,

```text
wedge^r E_N(P_1 wedge ... wedge P_r) != 0.          (0.1)
```

At least one coordinate `r` by `r` minor is therefore nonzero. Every entry
of that minor obeys the original Roy-small bound, so Hadamard gives the same
`r`-fold analytic gain. This uses genuinely distinct auxiliary polynomials;
it is not a power of one value and is linear in every coefficient column.

Replacing `P_1 wedge ... wedge P_r` by its primitive Pluecker vector only
divides all analytic minors by the positive saturation index. Thus finite
content cannot spoil smallness and no individually small saturated basis is
needed. With coefficient log-height `O(N)`, the exterior coefficient cost is
`O(rN)`, strictly below the gain `rN^u` for `u=27/20`.

This proves a raw adaptive-row exterior provider. It does not identify the
selected Roy rows with the fixed symmetric Hasse labels of an arbitrary
relation, and it does not prove survival through the actual T4 totalization.
Those are still the UAR interface.

```text
RAW_LINEAR_MULTIAUXILIARY_ROY_EXTERIOR:          PROVED
COMMON_ROY_BODY_FOR_ALL_COLUMNS:                 PROVED
ADAPTIVE_NONZERO_ROW_MINOR:                      PROVED
PRIMITIVE_PLUCKER_DIVISION_PRESERVES_SMALLNESS:  PROVED
ONE_FUNCTION_PRINCIPAL_POWER_USED:               FALSE
RAW_EXTERIOR_HEIGHT_SUBCRITICAL:                 PROVED
FIXED_SYMMETRIC_RELATION_LABEL_PLACEMENT:        OPEN
ACTUAL_T4_TOTALIZATION_SURVIVAL:                 OPEN
UAR:                                             OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. Exterior selection lemma

Let `F_Z` be a free coefficient lattice, let `E:F_C -> C^D` be injective,
and let `x_1,...,x_r` be rationally independent integral columns. Then `EX`
has rank `r`, so Cauchy--Binet gives

```text
sum_(|I|=r) |det((EX)_I)|^2
 =det((EX)^* EX)>0.                                (1.1)
```

Hence some row set `I` has a nonzero determinant. If every declared Roy
value satisfies `|E_i(x_j)|<=epsilon`, Hadamard gives

```text
0<|det((EX)_I)|<=(sqrt(r) epsilon)^r.              (1.2)
```

The row set may depend on the selected coefficient exterior. This is enough
for a raw zero estimate, but a prefix-compatible actual endpoint needs a
further labelled selection theorem.

## 2. Primitive content is favorable

Write the coefficient exterior in a based Pluecker lattice as

```text
x_1 wedge ... wedge x_r=g omega,
```

where `omega` is primitive and `g>=1` is the gcd of its coordinates. By
linearity of exterior powers,

```text
wedge^r E(omega)=wedge^r E(x_1 wedge ... wedge x_r)/g. (2.1)
```

Thus passing to the saturated rational span divides, rather than enlarges,
every analytic minor. This avoids the false requirement that a basis of the
saturation must remain individually inside the Roy body. The correct object
is the primitive determinant line.

If every `x_j` has coefficient log-height `O(N)`, then the Pluecker height is
`O(rN+r log dim F)`. For `r=N^(rho+o(1))`, `rho<=33/50`, this is negligible
against `rN^(27/20)`.

## 3. What this repairs and what it does not

For one polynomial, symmetric directional derivatives at a fixed scalar node
have rank one in each total degree, and monomial shifts give a principal
power. Distinct `P_j` remove both defects: (0.1) is an alternating value of
independent coefficient columns.

The arbitrary-relation production-Hasse block, however, has prescribed
labels `beta` and a prescribed based map through conormal and returned-face
roles. The adaptive row set from (1.1) has not been shown to equal those
labels. Nor is the quotient map from the raw analytic image to the actual T4
endpoint known to preserve this exterior with subcritical metric and Smith
cost. Therefore this theorem supplies the raw multivector input to UAR, not
UAR itself.

## 4. Reproduction

```text
python computations/check_t4_linear_multiauxiliary_roy_exterior_provider.py
```

