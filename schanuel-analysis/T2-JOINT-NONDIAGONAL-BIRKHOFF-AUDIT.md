# T2 joint non-diagonal Birkhoff audit

Date: 2026-11-25

## 1. Scope

This audit follows the positive `(3,3)` and exterior `(3,9)` self-loops of
the joint-bulk step

```text
T_(e,z)=F_(e-2)^(-1) D_(1+z/e) M_e F_e,   j=e/z, z!=0.
```

It asks whether the loop is merely a nilpotent coordinate shear that a
non-diagonal frame can absorb.  It does not treat the top cap, defect,
recovery, bottom cap, or endpoint pairing.

## 2. The smallest coordinate block is the whole vector space

At the exact regular point `(e,z)=(10,1)`, directed nonzero-entry trees from
coordinate `3` and from coordinate `9` each reach all ten coordinates.  A
nonzero specialization certifies that every tree edge is a nonzero rational
function.  Hence the smallest subspace spanned by coordinate axes and closed
under the exact rational support, containing either `3` or `9`, is the full
ten-dimensional space.

This excludes only coordinate subblocks.  It does not exclude a moving
rational or formal invariant flag.

The exact determinant can be computed without expanding the step, using
`det(colour) det(mode)` and the adjacent frame determinants.  It has Laurent
order zero and tends to one as `e` tends to infinity.  Thus the observed
positive directions must be balanced by negative directions in the complete
difference module.  The local self-loop does not by itself prove factorial
growth of the full determinant or of the endpoint solution.

## 3. Nilpotent high strata and a semisimple order-one stratum

At `z=1`, the matrices formed from entries of exact leading orders `3` and
`2` are respectively

```text
H3: (3,0)=40/3, (3,1)=-128,
H2: (2,0)=20/3, (2,1)=-64, (5,0)=-10, (5,1)=96.
```

Both have rank one and square zero.  Thus the highest visible powers are
nilpotent shears.

The situation changes at exact leading order one.  For general fixed
`z!=0`, the twelve nonzero entries of that order form a matrix `H1(z)` with

```text
rank H1=3,     rank H1^2=2,
char(H1)=lambda^8 (lambda-12z^2)(lambda+24z^2).       (1)
```

In particular the `12z^2` direction responsible for `(3,3)` is semisimple
inside this order stratum; it is not another square-zero shear.  The exterior
`(3,9)` loop has the same leading coefficient because

```text
T_33 ~ 12z^2 e,   T_99 ~ 1,
T_39 ~ 4z^2 e,    T_93 = O(e^-2),
```

so `T_33 T_99` supplies the leading term and the crossed product is lower
order.

`H1` is deliberately called an **order-stratum matrix**, not the coefficient
of an already constructed global Laurent normal form: entries in `H3` and
`H2` also have lower Laurent coefficients.  Therefore (1) is rigorous local
Newton data, but not yet a Birkhoff decomposition theorem for the full
system.

## 4. Formal, rational, and analytic conclusions

### Formal graded model

On the scalar graded model with multiplier `12z^2 e`, the exact factor

```text
g_e=(24z^2)^(-e/2) / Gamma(e/2+1)
```

satisfies

```text
g_e/g_(e-2)=1/(12z^2 e).                              (2)
```

Thus a Gamma-type, factorially conditioned normalization is the appropriate
candidate for this graded direction.  Equation (2) is not a construction of
a ten-dimensional formal frame: lifting it must first eliminate the
nilpotent `e^3,e^2` couplings and solve every subsequent homological equation.

### Rational category

For every nonzero rational scalar `r(e)`,

```text
r(e)/r(e-2) -> 1
```

and this ratio has degree zero.  Hence no rational scalar rescaling of the
graded line can cancel its factor `e`.  A general rational non-diagonal gauge
is not ruled out solely by this scalar observation, because a full moving
flag has not been constructed.  The exact new obstruction is sharper than
the old diagonal-power failure: any successful rational gauge must mix the
semisimple order-one direction with the nilpotent higher strata while keeping
both the gauge and inverse under polynomial control.

### Analytic/sectorial category

The Gamma expression is meromorphic and can be interpreted sectorially after
choosing branches for `(z^2)^(-e/2)`.  No uniform sector, Stokes matching,
real-chain conditioning estimate, or compatibility with the finite caps has
been proved.  It therefore supplies no analytic all-`B` frame and no endpoint
nonvanishing result.

## 5. Exact status

```text
coordinate invariant block containing 3 or 9: full 10D,
full determinant: order 0, limit 1,
highest order-3/order-2 strata: rank-one square-zero,
order-one stratum: contains semisimple roots 12z^2 and -24z^2,
scalar graded rational normalization: impossible,
scalar graded Gamma normalization: explicit,
full formal non-diagonal Birkhoff frame: OPEN,
full rational non-diagonal frame: OPEN,
uniform analytic/sectorial frame: OPEN,
all-B endpoint transversality: OPEN.
```

The reproducer is `computations/t2_joint_nondiagonal_birkhoff.py`.  It keeps
only ten-dimensional matrices, twelve symbolic order-one entries, six
higher-order entries, and two sparse closure trees; it never materializes
the `45 x 45` exterior matrix.
