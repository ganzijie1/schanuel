# Special congruence packets and the finite Toeplitz common-factor obstruction

Date: 2026-11-28

## 0. Verdict

Let

```text
delta=partial_Z+X partial_X,
M_r=X-sum_(j=0)^(r-1) Z^j/j!,
O_r=M_r delta^r.                                    (0.1)
```

Suppose one selects any special congruence sublattice of the literal source
kernel on which the factorial denominator of `O_r` cancels.  This can make
the individual outputs integral, but it cannot make their finite spectral
translates rationally span the global literal kernel.

The reason is independent of norms and denominators: every output is
divisible by the same polynomial `M_r`, and every allowed window translate
is `X^s M_r delta^r P`, still divisible by `M_r`.

In the global coefficient rectangle

```text
deg_Z<m,  deg_X<=B,
```

the space of multiples of `M_r` has dimension at most

```text
(m-r+1)B.                                          (0.2)
```

The literal global kernel has dimension

```text
d_B=m(B+1)-T.                                      (0.3)
```

Consequently the truncated Toeplitz rank deficit of **every** one-breaker
packet is at least

```text
d_B-(m-r+1)B=(r-1)B+m-T.                           (0.4)
```

At the active powers

```text
r=N^(23/20+o(1)), B=N^(3/5+o(1)),
m=N^(6/5+o(1)), T=N^(27/20+o(1)),                  (0.5)
```

the positive term `(r-1)B` has power `7/4`, strictly above the other terms.
Thus the rank deficit itself has power `7/4`.  No factorial content,
primitive normalization, choice of short inputs, or finite-place congruence
can repair it.

This closes the surviving one-breaker special-congruence direction.  A
multi-breaker construction remains logically possible only if its multiplier
ideal has enough finite-box dimension and its actual output Toeplitz matrix
has rank `d_B`.  An exact certificate for that condition is given below.

```text
SPECIAL_CONGRUENCE_CAN_MAKE_INDIVIDUAL_OUTPUTS_INTEGRAL: POSSIBLE
ONE_BREAKER_OUTPUTS_SHARE_M_R_FACTOR:                PROVED
SPECTRAL_TRANSLATION_REMOVES_COMMON_FACTOR:          FALSE
TRUNCATED_M_R_IDEAL_DIMENSION:                       (m-r+1)B
ONE_BREAKER_TOEPLITZ_RANK_DEFICIT:                   (r-1)B+m-T
ACTIVE_ONE_BREAKER_SPECIAL_PACKET_FULL_RANK:         FALSE
FACTORIAL_CONTENT_REPAIRS_RATIONAL_SPAN:             FALSE
MULTIBREAKER_FINITE_BEZOUT_CERTIFICATE:              SUFFICIENT
REFLECTED_PAIR_QUOTIENT_LENGTH:                      2r-2
ADJACENT_TAYLOR_PAIR_QUOTIENT_LENGTH:                r
ACTIVE_TWO_BREAKER_MULTIPLIER_DIMENSION_SCREEN:       PASSES
ACTIVE_MULTIBREAKER_CERTIFICATE:                     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Literal finite-box divisibility

Use coefficient polynomials

```text
P(Z,X)=sum_(i,j) p_(i,j) Z^i X^j.
```

The typed local map from the preceding audit is

```text
O_r:F_T(m-r+1,W-1)->F_T(m,W).                       (1.1)
```

For every rational source vector, not merely an integral or congruence
source vector,

```text
O_rP=M_r(delta^rP) in (M_r).                        (1.2)
```

Embedding the output packet at spectral location `s` is multiplication by
`X^s`; hence

```text
X^sO_rP=M_r(X^s delta^rP).                          (1.3)
```

The common factor is an exact polynomial identity.  It is not a congruence,
an asymptotic statement, or a statement in an infinite quotient.

The bidegree of `M_r` is `(r-1,1)`, with nonzero coefficients at both top
degrees.  Since `Q[Z,X]` is a domain, every multiple fitting in
`deg_Z<m,deg_X<=B` has a unique quotient satisfying

```text
deg_Z Q<m-r+1,  deg_X Q<=B-1.                       (1.4)
```

There are `(m-r+1)B` quotient monomials.  Multiplication by nonzero `M_r` is
injective, proving (0.2) exactly, not only as an upper bound.

## 2. Comparison with the global literal kernel

The global jet matrix has `m(B+1)` columns and full row rank `T`, so (0.3)
is exact.  All translated outputs from all local windows lie in

```text
F_T(m,B+1) intersect (M_r).
```

This intersection has dimension no larger than the ambient truncated ideal
dimension (0.2).  Subtracting gives (0.4).  Whenever

```text
(r-1)B+m>T,                                         (2.1)
```

the output span is therefore a proper rational subspace of the global
kernel.  This remains true if:

- every selected source is exceptionally short;
- `O_rP` is integral after complete factorial-content cancellation;
- all possible source vectors in every window are used;
- arbitrary rational linear combinations of all translated outputs are
  allowed.

Thus the failure is stronger than a height no-go.  The one-breaker branch
does not reach the correct rational object.

At (0.5), `(r-1)B` has exponent

```text
23/20+3/5=7/4,                                      (2.2)
```

whereas `T` and `m` have powers `27/20` and `6/5`.  Condition (2.1) holds
with a power gap, and the deficit has power `7/4`.

## 3. Why the congruence lattice itself does not change the conclusion

Put `D=(r-1)!` and `N_r=D O_r`, an integral coefficient operator.  The
largest source congruence lattice on which the output is integral is

```text
C_r={P in F_T integral: N_rP in D Z^(target)}.      (3.1)
```

It has full rational rank because `D F_T subset C_r`.  This observation is
why a denominator or index argument alone cannot rule out integral outputs:
the model map `(1/D)I` sends `D Z^d` back to `Z^d`.

However

```text
O_r(C_r) subset (M_r)                               (3.2)
```

still holds over `Q[Z,X]`.  Passing to a smaller special congruence packet,
dividing output content, or saturating its integral span does not remove a
rational polynomial factor: the saturation of a rational subspace contained
in `(M_r)` remains in `(M_r)`.  Hence (0.4) applies unchanged.

This separates two issues that should not be conflated:

1. exceptional content may repair integrality of individual outputs;
2. it cannot repair the missing rational channels caused by a common
   multiplier.

## 4. A verifiable sufficient certificate for several breakers

Let `O_a=M_a D_a` be finitely many typed literal-kernel maps, possibly with
different local widths.  Let `Y_a` be matrices whose columns are selected
integral outputs, already embedded in their local coefficient rectangles.
For global last spectral index `B`, form the finite block-Toeplitz matrix

```text
T_B(Y_1,...,Y_s)
 =[X^u y: y a column of Y_a,
           0<=u<=B-width(y)+1].                    (4.1)
```

The following is an exact sufficient certificate:

```text
FiniteBreakerBezout(B,H):
  J_B T_B=0;
  max_column ||T_B||_2<=H;
  rank_Q T_B=m(B+1)-T.                              (4.2)
```

The name emphasizes that (4.2) is the finite-boundary replacement for an
infinite polynomial Bezout slogan.  It immediately supplies integral vectors
of norm at most `H` which rationally span the literal global kernel.  No basis,
independence of the full packet, or HN flag is required.

Before constructing (4.2), the multiplier ideal gives a cheap necessary
screen:

```text
dim_Q ((M_1,...,M_s) intersect Box_(m,B+1))>=d_B.   (4.3)
```

For one multiplier, (4.3) is exactly the failed inequality (0.2)--(0.4).
For several multipliers, `gcd(M_a)=1` is necessary for eventual
one-variable-style generation but is not sufficient in `Q[Z,X]`, and even a
unit ideal without degree bounds does not prove the finite rank in (4.2).
The actual Toeplitz matrix must be checked or supplied with a degree-bounded
polynomial reconstruction.

### 4.1 Exact two-multiplier classification for the natural pairs

Write

```text
E_(r-1)(Z)=sum_(j=0)^(r-1) Z^j/j!,
M_r=X-E_(r-1)(Z).                                   (4.4)
```

Reflection of a width-bounded polynomial sends the multiplier, up to a
spectral monomial which only records the boundary placement, to

```text
M_r^vee=1-X E_(r-1)(-Z).                            (4.5)
```

The reflected-pair ideal has the exact presentation

```text
(M_r,M_r^vee)
 =(X-E_(r-1)(Z), 1-E_(r-1)(Z)E_(r-1)(-Z)).         (4.6)
```

For `r>=2`, the second polynomial has degree `2r-2`: its leading
coefficient is nonzero, although all odd powers cancel.  Therefore

```text
Q[Z,X]/(M_r,M_r^vee)
  ~=Q[Z]/(1-E_(r-1)(Z)E_(r-1)(-Z))                 (4.7)
```

has length exactly `2r-2`.  If `m>=2r-2`, the restriction of the quotient
map from the global coefficient box is already onto, because the box
contains `1,Z,...,Z^(2r-3)`.  Hence the reflected ideal's intersection with
the box has exact codimension `2r-2`.

There is a second natural pair with an even smaller quotient.  Since

```text
M_(r+1)-M_r=-Z^r/r!,                               (4.8)
```

one has

```text
(M_r,M_(r+1))=(X-E_(r-1)(Z),Z^r),                  (4.9)
```

whose quotient length and finite-box codimension are exactly `r` whenever
`m>=r`.

Thus both natural two-breaker pairs pass the multiplier-dimension screen at
the active powers: `m` has power `6/5>23/20`, and `T` has power
`27/20>23/20`, so eventually

```text
m>=2r-2 and T>=2r-2.                               (4.10)
```

This is a strict classification boundary, not a positive construction.
The one-breaker class is impossible by (0.4); the reflected and adjacent
two-breaker classes are **not** excluded by multiplier dimensions, but still
must pass the actual differential-output rank, integrality, and norm clauses
of (4.2).  Ideal dimension alone cannot certify any of those clauses.

## 5. Remaining multi-breaker target

A viable successor must use at least two channel couplers whose multipliers
do not leave a common finite-box base locus.  It must simultaneously prove:

1. factorial content or another integral normalization for each selected
   output;
2. the finite rank equality in (4.2), including both boundaries;
3. `max log norm<=log(covol(L_B))/d_B+o(N)`.

Reflection of one breaker is a natural candidate for a second multiplier,
but reflection invariance alone does not establish (4.3) or (4.2): two
bivariate polynomials can have gcd one and still have a common algebraic
zero, and their degree-bounded ideal may remain too small.  This is the next
strict algebraic gate; the one-breaker special-congruence route is closed.

## 6. Reproduction

Run

```powershell
python computations/check_t4_special_congruence_breaker_toeplitz_nogo.py
```

The checker verifies exact divisibility, truncated ideal dimensions, literal
jet-kernel containment, finite shifted-output rank deficits, the sufficiency
of (4.2) on positive small examples, and all active exponent comparisons.
