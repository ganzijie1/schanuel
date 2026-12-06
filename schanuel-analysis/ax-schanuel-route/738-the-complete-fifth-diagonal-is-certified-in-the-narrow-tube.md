# 738. The complete fifth diagonal is certified in the narrow tube

> **RETRACTED (2026-12-01).**  The claimed degree-five theorem is invalid:
> its cached determinants use Note 731's incorrect `i x+j y` Euler weight.
> Corrected caches are isolated and rebuilt from `i x-j y`; see Note 739.

Note 737 certifies prefix twenty after replacing the false coarse-rectangle
target by a narrow rational tube containing the exact reciprocal trajectory.
This note appends the last degree-five column `(2,3)`, completing all twenty-one
columns of the triangle `i+j<=5`.

## 1. Four covariant steps, one new direct source

The only new direct determinant is the seventeen-column minor obtained by
appending `(2,3)` to the common sixteen-column base.  It has 2478 expanded
terms.  Four applications of the gauge-corrected adjacent-minor identity

```text
A D = B delta(C)-C delta(B)+(lambda_C-lambda_B) B C              (1.1)
```

have correction terms

```text
3(y-x),  x-y,  2(x-y),  y-x.                                    (1.2)
```

The four numerators have 10726, 14065, 18249, and 23008 terms.  Every division
by the common-prefix determinant is exact in `Z[x,y]` with zero remainder.
The successive quotients contain 3355, 4288, 5607, and 6776 terms.  Thus no
18-, 19-, 20-, or 21-square determinant is computed directly.

The final quotient factors as

```text
Delta_21 = 29917468619617547059200 x^35 y^35 (x+y)^3 P_21(x,y). (1.3)
```

The mixed factor `P_21` has total degree 137, bidegree `(137,137)`, and 6805
nonzero terms.

## 2. Exact narrow-tube certificate

Define

```text
Q_21(x,c)=x^137 P_21(x,c/x).                                    (2.1)
```

It has bidegree `(274,137)` and 6805 terms.  Use the rational logarithm bounds
proved in Note 737 to place the entire trajectory in

```text
34657359/50000000 <= x <= 2079441543/2500000000,
594921882297303/781250000000000
    <= c <= 761500011132307309/10^18.                            (2.2)
```

The full tensor Bernstein table of `Q_21` on (2.2) has

```text
275*138=37950                                                    (2.3)
```

coefficients.  Every coefficient is strictly positive in one box.  Exact
FLINT matrix arithmetic applies the rational affine substitutions, performs
the forward power-to-Bernstein transform, and then recovers the complete
power matrix with the explicit inverse transform.  Therefore

```text
Q_21(x,c)>0                                                      (2.4)
```

throughout (2.2).  Equations (1.3)--(2.4) imply

```text
Delta_21((log 2)r,(log 3)/r)>0
```

for every `1<=r<=6/5`.

## 3. Complete degree-five Hermite theorem

The certified column order through degree five is

```text
(0,0),(0,1),(1,0),(0,2),(1,1),(2,0),
(1,2),(2,1),(3,0),(0,3),
(0,4),(1,3),(2,2),(3,1),(4,0),
(4,1),(5,0),(1,4),(0,5),(3,2),(2,3).                            (3.1)
```

Notes 730--738 prove that every prefix Wronskian in (3.1) is nonzero on the
whole interval, with the sign convention giving positive full Wronskians at
prefixes sixteen through twenty-one.  Hence all twenty-one functions form an
extended complete Chebyshev system.  Every ordered Hermite interpolation
determinant of total multiplicity at most twenty-one is nonzero; in
particular, this includes arbitrary node collisions and every relevant
Ferrers multiplicity pattern within this finite triangle.  Ordinary ordered
evaluation determinants are positive.

This is a finite degree-five theorem.  It is not yet the requested arbitrary
Ferrers-shape theorem.

## 4. The all-degree lesson

The computations isolate two structural facts that a uniform proof must
retain.

First, adjacent minors form a covariant Sylvester lattice.  Once one new
seventeen-column source is known, the whole new diagonal is propagated by
exact first-order divisions.  The correction is always the difference of the
two new column weights, so for equal total degree it is an integer multiple
of `x-y`.

Second, a fixed coarse product rectangle is false from prefix twenty onward.
The induction domain must be a tube around the actual invariant leaf.  The
degree-five tube of Notes 737--738 is much narrower than needed numerically,
but it is certified using only rational logarithm bounds.  A uniform theorem
must bound the permitted tube width as the diagonal degree grows.

The next target is therefore not prefix twenty-two in isolation.  It is a
signed-cone propagation theorem for the covariant Sylvester lattice on a
degree-dependent certified tube, together with quantitative control of
coefficient denominators and contents.  Only after that theorem can the
Hermite nonvanishing feed the critical `D^2` Philippon ledger from Note 729.

## Machine checks

- `tools/derive_reciprocal_ferrers_lambda5_prefix21.py` computes the single
  new 17-column source and performs four exact corrected divisions.
- `tools/check_reciprocal_ferrers_lambda5_prefix21_fast.py` verifies the
  factorization data, all 37950 positive Bernstein coefficients, and the exact
  inverse transform on the certified narrow tube.
- `lean_checks/ReciprocalFerrersLambda5Prefix21Check.lean` checks the final
  ordered-field sign assembly in (1.3).

## Status

- `THEOREM`: all twenty-one reciprocal functions with `i+j<=5`, in order
  (3.1), form an ECT system on `[1,6/5]`.
- `THEOREM`: every associated ordered Hermite determinant of total
  multiplicity at most twenty-one is nonzero.
- `CERTIFICATE`: prefixes twenty and twenty-one lie in a one-box strictly
  positive exact Bernstein cone on the certified narrow tube.
- `TARGET`: prove uniform covariant signed-cone propagation for arbitrary
  diagonals and quantify its arithmetic content gain.
