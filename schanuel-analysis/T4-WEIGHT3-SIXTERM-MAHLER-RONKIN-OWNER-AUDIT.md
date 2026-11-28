# T4 weight-three six-term Mahler--Ronkin owner audit

## 0. Verdict

The six-term threshold from the preceding audit is attainable without a
rank defect.  The integral Laurent family

```text
P_(s,t) = 16 + X - 2^s X^-1 + Y - 3^t Y^-1 + Z
```

has exactly two independent coefficient-circuit parameters.  At all four
points `(s,t) in {0,1}^2`, its coefficient-moduli Mahler Hessian is finite
and positive definite.  The checker proves this with exact rational partial
sums and an explicit tail bound, rather than by floating-point signs alone.

This is a genuine improvement over the four-term simplex: both positive
directions are algebraic coefficient moduli.  It is not yet the missing T4
terminal.  The polynomial supplies no theorem producing two independent
integral weight-three regulator classes, and the positive form has not been
identified with a motivic height pairing or attached to theta/Roy.

There is also an important terminology boundary.  Since the origin is in an
amoeba-complement component, the ordinary spatial Ronkin Hessian at the
origin is zero.  The positive matrix below is the Hessian of Mahler measure
in the two circuit-coefficient directions.

## 1. Support and its two circuits

Use the ordered exponent support

```text
A = (0, e1, -e1, e2, -e2, e3).
```

It contains six points of affine rank three.  Hence its coefficient quotient
by one common scalar and the three torus rescalings has dimension

```text
6-(3+1) = 2.
```

An integral basis of affine relations is

```text
c1 = (-2,1,1,0,0,0),
c2 = (-2,0,0,1,1,0).
```

For coefficient vector `(16,1,-a,1,-b,1)`, the corresponding circuit
invariants are

```text
I1 = -a/16^2,
I2 = -b/16^2.
```

Thus `a=2^s` and `b=3^t` drive two independent quotient directions.  They
cannot be removed by a change of torus variables.

## 2. Uniform avoidance of the amoeba contour

On the unit three-torus and for `(a,b) in {1,2} x {1,3}`,

```text
|P| >= 16-(1+a+1+b+1) >= 8.
```

Therefore `P` has no torus zero, the logarithm can be expanded uniformly,
and no contour singularity contaminates the Hessian.  The origin lies in the
amoeba complement.  Consequently the spatial Ronkin function is affine near
the origin and its spatial Hessian is zero.  Positivity occurs only after
varying the genuine circuit coefficients.

Integrating first in `Z` by Jensen reduces the measure to

```text
m(P) = CT log(16 + X-aX^-1+Y-bY^-1).
```

Here `CT` denotes the constant Fourier coefficient.

## 3. Exact convergent series and Hessian certificate

Put `u=log(a)` and `v=log(b)`.  Constant-term extraction gives the absolutely
convergent series

```text
m(a,b) = log(16)
  + sum_(k>=1) (-1)^(k+1)/(2k 16^(2k))
      sum_(i+j=k) (2k)!/(i!^2 j!^2) a^i b^j.
```

The entries of `H_uv` are obtained by inserting respectively `i^2`, `ij`,
and `j^2` into the inner sum.  Every quantity in a finite partial sum is
rational at the four selected points.

Let

```text
r=(2+a+b)/16,  q=r^2.
```

For any Hessian entry, the absolute tail after `k=N` is bounded by

```text
E_N = (1/2) sum_(k>N) k q^k
    = (1/2) q^(N+1) ((N+1)-Nq)/(1-q)^2.
```

At `N=10`, exact rational arithmetic verifies

```text
min(H_11^(N),H_22^(N))-E_N > 0,
(H_11^(N)-E_N)(H_22^(N)-E_N)
  - (|H_12^(N)|+E_N)^2 > 0
```

at all four points.  This is a rigorous interval version of Sylvester's
criterion, so it certifies positive definiteness of the infinite series.

After the label substitution `(u,v)=(s log 2,t log 3)`, representative
numerical values are:

| `(a,b)` | least eigenvalue | largest eigenvalue | determinant |
|---|---:|---:|---:|
| `(1,1)` | `0.0017921169` | `0.0045073921` | `8.0777735e-6` |
| `(1,3)` | `0.0017149190` | `0.0129488696` | `2.2206262e-5` |
| `(2,1)` | `0.0034931934` | `0.0044258785` | `1.5460450e-5` |
| `(2,3)` | `0.0033559477` | `0.0127077606` | `4.2646580e-5` |

The determinant column is numerical; the checker separately prints the
slightly smaller exact-certified lower bound before label rescaling.

## 4. All-place cost

At the four integral points the coefficient vector is primitive and contains
unit coefficients.  Its finite-place Gauss norm is therefore one at every
prime, so the nonarchimedean logarithmic Mahler cost is zero.  All nonunit
coefficients are supported only at `2` and `3`.

The projective coefficient height is

```text
h([16:1:-a:1:-b:1]) = log(16).
```

This does not mean the quotient coordinates are integral units.  Their
denominators are visible in

```text
I1=-2^s/2^8,  I2=-3^t/2^8.
```

Thus the circuit chart has a fixed prime-2 boundary cost even though the
Gauss Mahler cost of the polynomial itself vanishes.

## 5. Fixed-field jets: formal yes, genuine S-unit no

The earlier dense-jet obstruction has a precise refinement.  A second-order
formal logarithmic jet can be defined over `Q` by

```text
a = a0(1+epsilon+epsilon^2/2),
b = b0(1+eta+eta^2/2)
```

in a truncated Artin ring.  Therefore the local Hessian does not require a
growing number field if only a formal two-jet is needed.

By contrast, genuine exponent increments require values such as
`2^(1/q)` and `3^(1/q)`.  Their degrees are unbounded, and they do not give a
dense fixed-number-field family of `{2,3}`-units.  A formal jet is not by
itself an integral lattice of theta/Roy competitors.

## 6. Why this is not yet a rank-two weight-three owner

The family clears two necessary gates:

```text
coefficient quotient rank = 2,
positive finite circuit Hessian rank = 2.
```

It does not clear the motivic gate.  On a three-variable hypersurface the
natural Deninger construction starts from the single coordinate symbol
`{X,Y,Z}`.  This exhibits one distinguished class, without asserting that
the full motivic group has rank one.  Two derivatives of its period along
the base are two variations of that displayed class, not automatically two
independent integral classes in a weight-three regulator lattice.

Moreover, extension of the coordinate symbol across a compactification
requires control of boundary tame symbols (often expressed through a
temperedness condition on face polynomials).  The base face here is

```text
16 + X-aX^-1 + Y-bY^-1,
```

and no cyclotomic/tempered boundary theorem is supplied for this family.
Hence even one global integral regulator owner is not certified merely by
the Mahler integral.

The exact remaining attachment lemma is:

```text
construct integral classes xi_1,xi_2 in one fixed weight-three owner M,
prove rank_Z <xi_1,xi_2> = 2,
identify their positive height/regulator form with (or bound it below by)
the certified circuit Hessian,
and attach this lattice to theta/Roy with all boundary and height costs.
```

No cited Mahler-regulator result currently gives this statement for the
six-term family.  Therefore the status is

```text
SIX_TERM_COEFFICIENT_OWNER_DIMENSION: 2
ORIGIN_ON_AMOEBA_CONTOUR: FALSE
SPATIAL_RONKIN_HESSIAN: ZERO
CIRCUIT_LOG_MAHLER_HESSIAN: SPD
FINITE_PLACE_GAUSS_MAHLER_COST: 0
FIXED_Q_FORMAL_SECOND_JET: YES
FIXED_NUMBER_FIELD_DENSE_SUNIT_JET: NO
INDEPENDENT_WEIGHT3_REGULATOR_CLASSES: NOT_SUPPLIED
THETA_ROY_ATTACHMENT: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 7. Reproducibility

Run

```text
python computations/check_t4_weight3_sixterm_mahler_ronkin_owner.py
```

The checker verifies the affine-rank and circuit relations, the contour
margin, the exact series tail certificate at all four points, the scaled
eigenvalues, the arithmetic costs, and the owner status.
