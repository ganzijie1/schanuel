# T4 six-term `A=8,b=3` Gauss--Manin node/symbol audit

## 0. Verdict

For the optimized member

```text
P = 8Z + 3YZ^2 - 1 - XY^4Z^7 + X^-1 - Y^-1,
```

the primitive toric discriminant is

```text
Delta(8,3) = 874628343 = 3^2 * 97180927.
```

Both primes give exactly one torus singularity over the algebraic closure,
and both singularities are ordinary nodes.  Their arithmetic behaviour is
different:

```text
p=97180927: primitive discriminant valuation 1,
             transverse semistable nodal degeneration;

p=3:        primitive discriminant valuation 2,
             ordinary special-fibre node but nontransverse arithmetic
             contact, so the Z_3 model is not already semistable.
```

At both nodes `X,Y,Z` are units.  Consequently, on every exceptional
divisor introduced by resolving the node or the nontransverse `p=3` total
space,

```text
ord_E(X)=ord_E(Y)=ord_E(Z)=0
```

and the exceptional tame boundary of the coordinate symbol is exactly
zero.  Thus the unique existing class `{X,Y,Z}` has zero local motivic
Picard--Lefschetz singularity at both primes.  At `p=3`, this does not replace
the still-missing integral semistable/log-crystalline regulator comparison.

Changing `A` from 32 to 8 does not alter any proper Newton face.  The facet
Steinberg conclusion is unchanged: the non-torsion residue vanishes and the
remaining root-of-unity residue has exponent dividing two.

## 1. Large-prime node

For `p=97180927`, the Gale critical equations have one common root

```text
t = 49054265.
```

The coordinate reconstruction

```text
X = -1,
Y = (1-t)^-1,
Z = (1-2t)/8
```

gives

```text
(X,Y,Z) = (97180926,11749702,72769745) mod 97180927.
```

Direct substitution verifies

```text
P = X P_X = Y P_Y = Z P_Z = 0.
```

The determinant of the logarithmic Hessian is

```text
det H = 2782799 mod 97180927,
```

which is nonzero.  The parameter-space discriminant gradient is

```text
(Delta_A,Delta_b) = (79936606,93926144) mod 97180927,
```

also nonzero.  Since the target discriminant has valuation one, this is a
single ordinary node met transversally by the arithmetic section.

All three displayed coordinates are nonzero, so the coordinate symbol has
zero exceptional tame residue:

```text
partial_E {X,Y,Z}=0.
```

## 2. The prime-three node

Modulo three, the `bYZ^2` term disappears.  This makes the usual Gale
coordinate degenerate, so the node must be solved directly rather than by
blindly factoring the characteristic-zero resultant.

Let `w_i` be the six term-values.  Since `w_q=0`, the logarithmic critical
equations in characteristic three force

```text
w2=w1,
w3=w1,
wp=-w1.
```

The polynomial equation then forces `w1=2`.  Recovering coordinates gives

```text
X=2, Y=1, Z=2.
```

This derivation works over the algebraic closure and proves uniqueness; it
is not merely an enumeration of the eight rational torus points.  Direct
substitution gives the term vector

```text
(w0,w1,w2,w3,wp,wq)=(2,2,2,2,1,0)
```

and all four critical equations vanish.

The logarithmic Hessian satisfies

```text
det H = 2 mod 3,
```

so the special-fibre singularity is an ordinary node.  The primitive
discriminant divisor itself is smooth there:

```text
(Delta_A,Delta_b)=(1,2) mod 3
```

at `(A,b)=(2,0)`.  However,

```text
v_3(Delta(8,3))=2.
```

Thus the fixed arithmetic section is tangent to the smooth discriminant
divisor with intersection multiplicity two.  Locally, after an etale
coordinate change, this has the shape of an ordinary quadratic degeneration
whose smoothing parameter is `3^2` times a unit, not `3` times a unit.  The
special fibre is nodal, but the original total space over `Z_3` is not the
regular transverse semistable model.

The node still lies in the dense torus.  Since `(X,Y,Z)=(2,1,2)` consists of
units, blowing up the nonregular total space never gives a zero or pole of
these coordinate functions along a new exceptional divisor.  Hence every
exceptional tame residue of `{X,Y,Z}` remains zero throughout a semistable
resolution.

This is a motivic localization statement.  It does not yet construct the
integral Hyodo--Kato, syntomic, or log-crystalline realization at `p=3`,
where monodromy and the multiplicity-two base contact must still be tracked.

## 3. Boundary 2-torsion

The two parameter monomials are strict interior points of the Newton
tetrahedron.  Replacing the coefficient `32` by `8` changes no proper face
polynomial.  Every facet still has boundary coefficients

```text
(-1,-1,+1,-1)
```

and reduces to a root-of-unity trinomial.  The Steinberg part of the tame
residue is zero; undoing signs can leave only symbols `{-1,u}`, killed by
two.  Therefore

```text
facet non-torsion residue:       zero,
facet residual torsion exponent: divides 2.
```

At the interior nodes the result is stronger: their exceptional residue is
literally zero, including at `p=3`.  The facet 2-torsion and the nodal local
residue are different localization components and must not be conflated.

## 4. Gate consequence

The optimization from `A=32` to `A=8` reduces four odd auxiliary nodal
primes to one large odd prime plus the label prime three.  For the existing
coordinate symbol, neither node creates an exceptional tame-symbol cost:

```text
P97180927_NODE_COUNT: 1
P97180927_ORDINARY_TRANSVERSE: YES
P97180927_COORDINATE_K3_TAME: ZERO

P3_NODE_COUNT: 1
P3_SPECIAL_FIBRE_ORDINARY: YES
P3_ARITHMETIC_TRANSVERSE: NO (intersection multiplicity 2)
P3_COORDINATE_K3_TAME_AFTER_RESOLUTION: ZERO

FACET_2_TORSION_CHANGED: NO
```

The remaining gaps are structural:

```text
SUPPLIED_INDEPENDENT_MOTIVIC_CLASSES: 1
SECOND_CLASS: NOT_DEFINED
P3_INTEGRAL_LOG_CRYSTALLINE_COMPARISON: NOT_SUPPLIED
RANK2_ALL_PLACE_HEIGHT: NOT_SUPPLIED
THETA_ROY_ATTACHMENT: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_a8_b3_gm_node_symbol.py
```

The checker verifies the exact discriminant factorization, the number and
coordinates of nodes, all critical equations, Hessian determinants,
parameter-discriminant gradients, arithmetic intersection multiplicities,
zero exceptional tame coefficients, and invariance of the facet 2-torsion
statement.
