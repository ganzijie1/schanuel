# T4 rank-two determinant-line interpolation no-go

Date: 2026-11-27

## 1. Verdict

The rank-two polydisc construction genuinely supplies many independent
integer coefficient columns whose complete analytic Roy samples are
`exp(-U)`-small, with `U=N^(27/20+o(1))`.  It cannot be completed by a
subcritical complex interpolation inverse from analytic samples back to the
integer coefficient endpoint.

Let `X` be any `L by r` matrix of independent integer coefficient columns,
let `A` be any analytic sampling matrix with `S` rows, and put `Y=AX`.  If

```text
max_(s,j)|Y_(s,j)| <= exp(-U),                          (1.1)
```

then

```text
||wedge^r Y||_2 <= S^(r/2) exp(-rU).                   (1.2)
```

On the other hand `wedge^r X` has integral coordinates and is nonzero, so

```text
||wedge^r X||_2 >= 1.                                  (1.3)
```

If a complex based interpolation operator `B` satisfies `BY=X`, then

```text
1 <= ||wedge^r B|| ||wedge^r Y||
  <= ||B||^r S^(r/2) exp(-rU),                         (1.4)
```

and therefore

```text
log ||B|| >= U-(1/2)log S.                             (1.5)
```

For every polynomial-size Roy packet, `log S=O(log N)=o(U)`.  Thus every
such inverse costs at least

```text
N^(27/20+o(1)),                                        (1.6)
```

not `o(N^(27/20))`.  On the determinant line itself the required multiplier
has logarithmic norm at least `rU-(r/2)log S`; for `r=6` this is
`6U-o(U)`.  This consumes the complete six-column Archimedean gain.

The conclusion remains true after replacing `X` by the integral
coefficient/relationship endpoint `(J tensor J)X`: that matrix is integral
and injective, hence its nonzero exterior again has norm at least one.  If a
fixed denominator is cleared first, apply the argument to the cleared
integral exterior.  A finite denominator cannot turn the critical
Archimedean inverse into a subcritical one.

```text
COMPLEX_BASED_INTERPOLATION_INVERSE_HEIGHT_O_OF_U:      IMPOSSIBLE
SIX_COLUMN_DETERMINANT_LINE_INVERSE_COST:               AT_LEAST_6U_MINUS_O_U
NONZERO_COMPLEX_MINOR_IS_ARITHMETIC_LOWER_BOUND:         FALSE
COEFFICIENT_ENDPOINT_AND_ANALYTIC_ENDPOINT_SAME_OWNER:  NOT_FROM_INTERPOLATION
ADELIC_OR_CHAIN_AUGMENTATION_PAIRING_STILL_REQUIRED:    TRUE
FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:                OPEN
SCHANUEL_PROVED:                                        FALSE
```

This is a structural no-go for the proposed interpolation route, not a no-go
for the polydisc halo.  The latter remains valid.  It says that the missing
pairing must use additional arithmetic information - for example a single
adelic determinant line or an integral chain augmentation whose finite and
infinite owners are proved together.  A nonzero complex minor, even one
coming from a totally positive or extended-Chebyshev sampling matrix, has no
arithmetic lower bound at generally transcendental Roy nodes.

## 2. Why adaptive six labels do not evade the bound

Full analytic sampling is injective at the current tuple, so six independent
short columns have at least one nonzero analytic `6 by 6` minor.  Allowing
the six analytic rows to be selected adaptively proves nonvanishing, but
does not reduce the cost.

Every entry of every such minor is bounded by `exp(-U)`.  Hadamard gives

```text
|det Y_I| <= 6^3 exp(-6U).                              (2.1)
```

If `det Y_I != 0`, its reciprocal therefore has

```text
log |det Y_I|^(-1) >= 6U-3log 6.                       (2.2)
```

The determinant is generally a transcendental complex number.  Calling it
"primitive", or assigning it the integer content of a different
coefficient minor, does not produce a product-formula owner.  An exact based
map between those two determinant lines would have the lower bound (2.2).

The same obstruction applies to Waldschmidt-Roy interpolation determinants,
Hermite interpolation, confluent ECT minors, and a tensor product of their
matrices.  Better formulas can prove that a minor is nonzero; they cannot
make the inverse of an already `exp(-6U)`-small determinant have logarithmic
height `o(U)`.

## 3. Exact affine-fibre dimension audit

The independent-column claim used by the polydisc halo does survive strict
checking.  Let a partition of `{0,...,X}^L` have at most `B_box` cells.  A
largest cell `F` has

```text
card(F) >= (X+1)^L/B_box.                              (3.1)
```

If its real affine hull has dimension `d`, some projection to `d` coordinate
axes is injective on that affine hull.  Since every projected coordinate is
an integer in `[0,X]`,

```text
card(F) <= (X+1)^d.                                    (3.2)
```

Combining (3.1)-(3.2) and using that `d` is an integer gives

```text
d >= L-floor(log(B_box)/log(X+1)).                     (3.3)
```

Differences from one base point span the direction space of the affine hull,
are integral, have coefficient sup norm at most `X`, and remain inside the
doubled analytic box.  Hence (3.3) is the exact conservative independent
dimension bound.  The earlier `ceil` version was valid but weaker by at most
one dimension.

There are two qualifications, neither of which invalidates the analytic
halo:

1. The selected difference lattice need not be primitive.  Its nonzero
   integer exterior still has Euclidean norm at least one, which is all that
   is used in (1.3).
2. Large affine dimension does not force full image under a prescribed
   rank-six projection.  Therefore (3.3) does not prove fixed-`B3` survival.

## 4. Coefficient endpoint versus analytic endpoint

The tautological complex map

```text
C=A (J tensor J)^(-1)                                  (4.1)
```

does intertwine the rational coefficient endpoint with analytic sampling.
Its entries involve the generally transcendental node values.  It is not an
integral based map and has no number-field height.  Restricted to any six
halo-small columns on which an inverse exists, equations (1.4)-(1.6) force
critical inverse norm.

Thus the two statements proved previously remain separate:

```text
coefficient endpoint: integral nonzero exterior with controlled finite owner;
analytic endpoint:    nonzero adaptive minor with exp(-6U) upper bound.
```

The missing theorem is not an interpolation estimate.  It is a global
arithmetic identity showing that both are local realizations of one adelic
or chain-level determinant class, with every finite contribution explicitly
owned.  No such identity is presently proved.

## 5. Reproduction

Run

```powershell
python computations/check_t4_r2_determinant_line_interpolation_nogo.py
```

The checker verifies the exterior-norm inequalities, the critical inverse
cost at the current exponent, exhaustive finite affine-fibre examples, and
the strengthened floor formula.

