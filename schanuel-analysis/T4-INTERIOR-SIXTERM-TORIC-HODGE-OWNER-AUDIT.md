# Interior six-term toric Hodge-owner audit

## 1. New ownership signal

The nonpyramidal six-term candidate is supported on all lattice points of a
normalized-volume-seven tetrahedron: four vertices and two strict interior
points `p,q`.  Those two points do more than count coefficient moduli.  For a
nondegenerate toric hypersurface compactification they index the two
holomorphic surface forms.

Thus the candidate has a natural rank-two `H^(2,0)` Hodge bundle aligned with
the two interior coefficient directions.  This is a genuine geometric owner
candidate absent from the pyramid/Jensen example.

## 2. Exact age and Ehrhart data

The simplex quotient is cyclic of order seven with barycentric weights

```
(1,1,1,4) mod 7.
```

The ages of its seven elements are

```
k:    0 1 2 3 4 5 6
age:  0 1 1 2 2 3 3.
```

Hence its Ehrhart `h*` vector is

```
h*=(1,2,2,2).
```

In particular the simplex has exactly two strict interior lattice points,
the classes `k=1,2`, with barycentric numerators

```
(1,1,1,4), (2,2,2,1).
```

These are exactly the points `p,q` in the interior-tempered audit.

## 3. Toric residue forms

For a smooth nondegenerate compactification `S_(a,b)` of a Laurent surface
with Newton polytope `Delta`, the standard toric residue description indexes
`H^0(S,K_S)=H^(2,0)(S)` by strict interior lattice points of `Delta`.
Consequently

```
p_g(S)=h^(2,0)(S)=2,
```

with residue representatives of the form

```
omega_p = Res(X^p Omega/P),
omega_q = Res(X^q Omega/P).
```

The two variable coefficients multiply precisely `X^p,X^q`.  Their circuit
projection matrix has determinant seven, so neither direction is a torus
rescaling or common coefficient scaling.  They form the complete
two-dimensional algebraic coefficient quotient.

This supplies a canonical complex rank-two Hodge bundle and a positive
Hodge metric on its fibers.  It does not yet prove that the pullback metric
on the two parameter directions equals the Mahler Hessian, or that the
infinitesimal period map is everywhere nonsingular at the arithmetic target.

## 4. Integral and self-dual boundary

The rank-two `H^(2,0)` bundle is not a rank-two rational flat subsystem.
Complex conjugation adds `H^(0,2)`, and monodromy can generate further
`H^(1,1)` directions.  The integral owner is the full primitive middle
cohomology lattice with its intersection form.

After Tate twists, projective Poincare duality correctly pairs

```
H^2_prim(S)(2) tensor H^2_prim(S)(3) -> Q(3).
```

This gives a natural full-lattice self-dual supplier and avoids the odd pure
Hodge--Tate obstruction.  But selecting only `omega_p,omega_q` is not an
integral projection.  A proof still needs:

1. an integral Gauss--Manin lattice at all places;
2. the saturated comparison from the circuit Euler lattice into the period
   variation;
3. a Weil/Hodge positive form whose arithmetic normalization is explicit;
4. the coordinate-symbol higher normal function and its boundary extension;
5. strict return after the index seven and discriminant primes; and
6. theta/Roy attachment to the same full owner.

## 5. Status

```
SIMPLEX_HSTAR: (1,2,2,2)
STRICT_INTERIOR_LATTICE_POINTS: 2
TORIC_H20_RANK: 2
INTERIOR_COEFFICIENT_DIRECTIONS_MATCH_H20_LABELS: YES
RANK2_RATIONAL_FLAT_SUBSYSTEM: NOT_PROVED
INTEGRAL_PRIMITIVE_H2_OWNER: CANDIDATE
HODGE_METRIC_EQUALS_MAHLER_HESSIAN: NOT_PROVED
ALL_PLACE_RETURN: OPEN
SCHANUEL_PROVED: FALSE
```

