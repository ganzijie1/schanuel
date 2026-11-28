# Confluent scale-translation spectral bridge

## 0. Purpose

This note proposes an exact algebraic bridge between the one-parameter Roy
orbit and the two commuting directions needed by `RE-6`.  The bridge keeps
the selected Roy polynomial on one coefficient module.  Its analytic
smallness and theta-multiplicity supplier are still conditional, so it is
not a Schanuel proof.

## 1. The orbit-step operator

On

```text
V_(A,B)=Q[Z,W]_(deg_Z<=A,deg_W<=B)
```

fix a nonzero integer step `U` (or a rational step whose height is retained)
and define

```text
S_U P(Z,W)=P(Z+U,2W).                                  (1.1)
```

This is the exact transition between consecutive scale-translation orbit
nodes.  On the `W`-degree-`j` block it is

```text
S_U|j = 2^j exp(U partial_Z).                           (1.2)
```

Translation on polynomials of degree at most `A` is one unipotent Jordan
block over `Q`.  Therefore

```text
minpoly(S_U)=product_(j=0)^B (X-2^j)^(A+1),             (1.3)
ker(S_U-2^j)^(A+1)=W^j Q[Z]_(<=A).                     (1.4)
```

The `B+1` different `W` directions are thus already encoded in one orbit
operator, but as confluent generalized eigenspaces of multiplicity `A+1`.

## 2. Exact spectral projectors and logarithmic recovery

Chinese remaindering for the pairwise coprime factors in (1.3) gives unique
polynomials `E_j(X)` modulo the minimal polynomial such that

```text
E_j=1 mod (X-2^j)^(A+1),
E_j=0 mod (X-2^k)^(A+1), k!=j.                         (2.1)
```

Consequently `E_j(S_U)` is exactly the projector onto
`W^j Q[Z]_(<=A)`.  On that block put

```text
N_j=2^(-j)S_U-1.
```

Since `N_j^(A+1)=0`, the logarithm terminates and gives the literal identity

```text
U partial_Z
 =sum_(r=1)^A (-1)^(r+1) N_j^r/r.                    (2.2)
```

The Euler operator `W partial_W` is `j` on the same block.  Hence the Roy
operator

```text
L=partial_Z+W partial_W                                (2.3)
```

and the pure REMBT lowering `partial_Z=L-W partial_W` are both recovered on
the same selected coefficient object.  No second Roy polynomial is chosen.

## 3. Denominator scale

On the explicitly `W`-graded coefficient module, `E_j(S_U)` is the literal
zero-one block projection and has intrinsic denominator one.  A denominator
appears only when a consumer sees orbit powers and must represent this
projector as a rational polynomial in `S_U`.

The Hermite-CRT construction of one projector differentiates the reciprocal
of

```text
product_(k!=j)(X-2^k)^(A+1)
```

only through order `A`.  Clearing these Taylor coefficients, the powers
`2^(-j)`, `1/r` in (2.2), and `U^(-1)` gives the safe orbit-polynomial bound

```text
log D_j = O((A+1) B^2 + A log A
            +(A+1) log H(U)).                         (3.1)
```

This is a one-projector representation bound, not an intrinsic projection
cost and not a claim that all projectors may be charged independently.  On
the full Roy scales `A=N^(6/5+o(1))`, `B=N^(3/5+o(1))` with subcritical
`H(U)`, its leading exponent is `12/5`, below the existing final height
allowance `52/15`.  A synchronized restricted block with
`A'=B=N^(3/5+o(1))` would have exponent `9/5`, but its sufficiency for the
full Roy determinant is not proved.  The full cost is above the smaller
`27/20` interpolation subbudget, so ownership must be assigned to the final
same-object consumer rather than hidden in a local basis change.

## 4. Role of theta multiplicity

If `S_U` is available only through ordinary orbit samples, generic polynomial
functional calculus in (1.3) needs up to `(A+1)(B+1)` consecutive powers and
recreates the known range obstruction.  The useful theta input is therefore
precise:

```text
ThetaConfluentMultiplicity(A+1):
  provide the order-0,...,A generalized-eigen jets at each of the B+1
  scale eigenvalues without extending the orbit-node range by a factor A.
                                                               (4.1)
```

With (4.1), only `B+1` scale nodes are needed and multiplicity is supplied
vertically.  Without (4.1), the bridge is an exact finite algebra identity
but not an admissible asymptotic Roy construction.

For a symbolic translation coordinate `U`, (2.2) first recovers
`U partial_Z`.  Dividing by `U` requires a declared localization or
specialization owner; `CS-1` may not treat symbolic `U` as an integral unit.

## 5. Conditional RE-6 interface

The bridge supplies `RE-6` if one proves all of the following on the actual
selected Roy packet:

```text
CS-1  the labelled orbit transition is literally S_U;
CS-2  theta lifting supplies the confluent multiplicities (4.1);
CS-3  Roy smallness survives the Hermite-CRT functionals with cost (3.1);
CS-4  the projected pure-lowering block is the REMBT marked edge object;
CS-5  the projector denominator is charged once on the final determinant;
CS-6  the selected complex embedding and branch are retained for RE-8.
```

The present corpus proves the finite algebra behind `CS-1` after an orbit
packet is emitted, but does not prove `CS-2`--`CS-6`.  In particular, formal
theta multiplicity cannot be counted unless it produces the actual
generalized-eigen jets consumed by (2.1).

```text
SCALE_TRANSLATION_MINIMAL_POLYNOMIAL: PROVED
CONFLUENT_W_DEGREE_PROJECTORS: PROVED
PURE_Z_DERIVATIVE_BY_BLOCK_LOGARITHM: PROVED
ONE_PROJECTOR_FULL_ROY_DENOMINATOR_EXPONENT: 12/5
RESTRICTED_SYNCHRONIZED_BLOCK_EXPONENT: 9/5
RESTRICTED_BLOCK_SUFFICIENCY_FOR_FULL_ROY: OPEN
INTRINSIC_W_GRADED_PROJECTOR_DENOMINATOR: 1
RATIONAL_OR_SYMBOLIC_U_HEIGHT_OWNER_REQUIRED: TRUE
THETA_CONFLUENT_MULTIPLICITY_SUPPLIER: OPEN
ROY_SMALLNESS_AFTER_CONFLUENT_PROJECTION: OPEN
REMBT_RE6_ACTUAL_BIVARIATE_ATTACHMENT: OPEN
SCHANUEL_PROVED: FALSE
```
