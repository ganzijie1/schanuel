# T2 five-packet observability: modular Casoratian audit

Date: 2026-11-26

## 1. Outcome

Let

```text
D_B = det O_B^(5),
O_B^(5) = [K_B; K_(B+2)C_B; ...;
           K_(B+8)C_(B+6)...C_B].
```

Exact rational construction followed by reduction modulo two primes proves

```text
D_B != 0 for every integer 5 <= B <= 18.
```

Both parity branches have seven certified values, and no first zero occurs in
the certified window.  This is a finite exact certificate, not a proof by
interpolation and not an all-parameter theorem.

The same data strictly exclude several small scalar Ore templates for `D_B`.
After using zero curvature to form

```text
tau_B = det(O_(B+2)) det(C_B) / det(O_B) = det T_B,
```

the simplest templates still fail.  Thus the present evidence does not
support a low-degree rational-product formula for either the Casoratian or
its companion multiplier.

Current status:
`FINITE NONZERO THROUGH B=18; ALL-B OBSERVABILITY: OPEN`.

## 2. Why modular nonzero is exact

Every entry of `O_B^(5)` is rational.  For primes not dividing its entry
denominators, reduction is a ring homomorphism.  A nonzero determinant
residue therefore proves the rational determinant is nonzero.  The checker
uses `p=1000003` and `p=1000033`; all twenty-eight residues are defined and
nonzero.

The residues, ordered by `B=5,...,18`, are

```text
p=1000003:
819433, 20128, 109203, 275602, 597113, 362441, 736602,
846661, 453582, 396708, 117690, 991846, 349297, 664105

p=1000033:
731712, 578652, 42694, 536862, 650719, 623429, 389658,
826699, 483568, 941394, 822414, 854869, 680779, 106381.
```

The deep checker recomputes one parameter at a time and clears all transfer
caches after each value.  Hence it never stores a growing chain.

## 3. Projective normalization did not expose a small product

To remove arbitrary row scales, each pulled-back `2 x 10` packet was replaced
by its unique RREF representative in its current pivot chart.  Stacking the
five representatives gives a normalized Pluecker/Casoratian determinant
`Dhat_B` with exactly the same zero set while those charts are legal.

The exact sizes are:

| `B` | sign `Dhat_B` | numerator digits | denominator digits |
|---:|:---:|---:|---:|
| 5 | + | 457 | 475 |
| 6 | + | 483 | 504 |
| 7 | - | 639 | 671 |
| 8 | + | 663 | 698 |
| 9 | - | 836 | 882 |
| 10 | + | 860 | 909 |
| 11 | - | 1047 | 1108 |
| 12 | + | 1061 | 1125 |

Already at `B=5`, the unnormalized numerator has 414 digits.  Trial division
through `10000` removes only the factor `2129`; the remaining cofactor has
410 digits.  The denominator is smooth but contains many local transfer
factors.  These facts do not prove irreducibility or rule out a non-obvious
product formula; they show only that row normalization does not reveal one.

The signs in the table depend on the RREF orientation convention.  Only
nonvanishing is projectively meaningful here.

## 4. Finite Ore exclusions

On each parity branch write the seven residues as `y_j`.  Over both primes,
the matrix for

```text
sum_(i=0)^r p_i(j)y_(j+i)=0,   deg p_i <= d
```

has full column rank in every box

```text
(r,d) = (1,0), (1,1), (1,2), (2,0), (3,0).
```

In particular, a first-order rational ratio with numerator and denominator
degrees at most two is excluded by these samples.

For the twelve exact modular values of `tau_B`, six on each parity branch,
the full-column-rank boxes are

```text
(r,d) = (1,0), (1,1), (2,0).
```

This rules out the first zero-curvature simplifications (constant or
linear-over-linear first-order ratio, and constant-coefficient order two)
in the certified data.  It does not prove either sequence non-holonomic and
does not test larger degrees, orders, gauges, or matrix recurrences.

## 5. Correct all-parameter target

The minimum next theorem is

```text
UniformFivePacketObservability:
  for every integer B>=5,
  det O_B^(5) != 0.
```

A useful proof should not guess `D_B` directly from its large values.  It
should identify the ten pulled-back covectors with a filtered exterior basis
or derive a block Casoratian factorization from the ambient zero-curvature
squares.  Equivalent acceptable targets are:

```text
1. a symbolic LU decomposition of O_B^(5) with every pivot proved nonzero;
2. a five-plane transversality theorem in Gr(2,10);
3. a closed matrix recurrence whose determinant multiplier has a proved
   nonzero product formula.
```

Even this theorem only makes the five-packet companion cocycle legal.  The
central result additionally requires an invariant avoidance statement for
the distinguished state:

```text
rank((T_(B-2)...T_5 X_5)[0:2,:])=2.
```

Neither statement is inferred from the finite modular scan.

## 6. Reproduction

Fast certificate/rank audit:

```text
python computations/check_t2_five_packet_observability_modular_scan.py
```

Low-memory recomputation of every rational transfer and residue:

```text
python computations/check_t2_five_packet_observability_modular_scan.py --deep
```
