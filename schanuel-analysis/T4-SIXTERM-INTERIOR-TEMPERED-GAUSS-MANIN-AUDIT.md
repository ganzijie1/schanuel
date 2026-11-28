# T4 six-term interior-tempered Gauss--Manin audit

## 0. Verdict

There is a six-term replacement that removes the boundary defect and the
Jensen weight drop of the previous family.  It is

```text
P_(a,b) = 16 a X^p + b X^q
          - X^v0 - X^v1 + X^v2 - X^v3,
```

with

```text
v0=(0,0,0), v1=(1,4,7), v2=(-1,0,0), v3=(0,-1,0),
p=(0,0,1), q=(0,1,2).
```

The points `p,q` are strict interior lattice points of the Newton
tetrahedron.  Consequently every proper face is independent of `a,b`.
Every edge polynomial is cyclotomic, while every facet polynomial is a
root-of-unity trinomial and its rational tame residue is killed by a
Steinberg relation.  The coefficient-log Mahler Hessian is rigorously SPD at
all four points `(a,b) in {1,2} x {1,3}`.

This repair has two exact costs.  First, moving two parameters strictly into
a tetrahedron can never retain a unit circuit comparison: the minimum index
is seven, and this example realizes it.  Second, at the target `(a,b)=(2,3)`
the primitive toric discriminant contains the auxiliary primes
`11,13,1249,16844371`.  Euler divided powers remove the old radical-jet
objection, but no cancellation of these Gauss--Manin primes has been proved.

## 1. The minimal interior lattice packet

The two barycentric identities are

```text
7p = v0 + v1 + v2 + 4v3,
7q = 2v0 + 2v1 + 2v2 + v3.
```

All eight displayed barycentric numerators are positive, so both points are
strictly interior.  The normalized volume of the tetrahedron is seven.  A
primitive basis of the full affine-relation lattice is

```text
r1 = ( 0, 0, 0, 1,-2,1),
r2 = (-1,-1,-1,-1, 1,3),
```

in the order `(v0,v1,v2,v3,p,q)`.  Its projection to the two interior
coefficients is

```text
M = [-2  1]
    [ 1  3],       |det M|=7.
```

Thus the two circuit characters are, up to signs,

```text
z1 = b/(16a)^2,
z2 = (16a)b^3,
```

and the primitive character lattice sees the label directions through an
index-seven comparison.  The coefficient variables themselves remain
independent; the index is an integral quotient cost, not a real rank defect.

The index is optimal.  If a strict interior point has order `d` in the
vertex-lattice quotient, its four barycentric residues are positive integers
summing to `d`, hence `d>=4`.  If two distinct interior classes generated a
subgroup of order at most six, that subgroup would have to be cyclic of
order `4`, `5`, or `6`.  Enumerating the positive partitions of these three
integers and their unit multiples shows that each cyclic group has at most
one age-one class.  For order seven, the weights `(1,1,1,4)` have two:
multipliers `1` and `2`, giving precisely the two identities above.

Therefore

```text
two strict interior parameters in a six-term three-variable simplex
imply circuit comparison index >= 7.
```

In particular, simultaneous strict interiority and unit comparison are
impossible at the six-term threshold.

## 2. Boundary extension and the precise tempered statement

The interior monomials never occur in a proper face polynomial.  The four
vertex coefficients are `(-1,-1,+1,-1)`.  Hence every edge polynomial is a
binomial whose coefficient ratio is a root of unity.

Each facet contains three affinely independent vertex monomials.  After a
monomial factor and root-of-unity rescaling its equation is

```text
1+U+V=0.
```

On this curve the relevant two-fold coordinate symbol reduces, modulo
root-of-unity symbols, to `{x,1-x}=0`.  Thus every facet tame residue of the
coordinate `K_3` symbol is zero rationally.  Integrally, this argument leaves
at most root-of-unity torsion (here 2-primary); it does not prove literal
integral zero.

There is a useful distinction:

```text
edge-cyclotomic / rational-tame tempered: YES,
full facet polynomial a product of cyclotomics: NO.
```

The stronger condition is impossible for this minimal support.  A product
of cyclotomic polynomials in monomials has zonotopal Newton polygon, whereas
a facet here is a triangle.

## 3. No Jensen weight drop

The previous polynomial had the form `Q(X,Y)+Z` and `|Q|>1`, so Jensen's
formula reduced its Mahler measure exactly to `m(Q)`.  That cannot happen
here after any integral monomial coordinate change.  A support of the form
`Q(X,Y)+cZ` has lattice width one and therefore no strict interior lattice
point.  The new Newton tetrahedron has two displayed strict interior points.

More generally, deleting any one of the six support points leaves affine
rank three.  Thus no five terms are coplanar, and the family cannot be put in
the form `Q(X,Y)+cZ^k` for any `k` by a monomial `GL_3(Z)` change.  This
excludes the same one-monomial Jensen elimination even without a width-one
assumption.

The constant-term computation gives a second diagnostic: the partial
coefficient Hessian first acquires nonzero determinant at order seven,
exactly the normalized-volume/circuit index.  The second direction is a
genuine three-dimensional circuit interaction, not curvature inherited
from a two-variable boundary polynomial.

## 4. Exact SPD certificate

After division by `X^p`, write

```text
P/(16a X^p) = 1 + F_b/(16a).
```

On the unit torus, `|F_b|<=4+b`.  At all four selected points,

```text
(4+b)/(16a) <= 7/16,
|P| >= 16a-(4+b) >= 9.
```

Therefore

```text
m(P)=log(16a)+sum_(n>=1) (-1)^(n+1) CT(F_b^n)/(n(16a)^n)
```

converges absolutely with two logarithmic coefficient derivatives.  The
checker computes the constant terms through `N=30` over the rationals while
retaining the exact exponent of `b`.  Every Hessian-entry tail is bounded by

```text
E_N = sum_(n>N) n r^n
    = r^(N+1)((N+1)-Nr)/(1-r)^2,
r=(4+b)/(16a).
```

Interval Sylvester inequalities prove SPD.  After substituting the label
directions `(log 2,log 3)`, the numerical eigenvalues are

| `(a,b)` | least eigenvalue | largest eigenvalue |
|---|---:|---:|
| `(1,1)` | `9.7169e-7` | `1.1942e-2` |
| `(1,3)` | `8.9260e-7` | `3.4232e-2` |
| `(2,1)` | `7.8432e-9` | `3.0376e-3` |
| `(2,3)` | `7.6747e-9` | `9.0075e-3` |

These decimals are descriptive only; the signs are certified by rational
partial sums and rational tails.

## 5. Integral Euler jets

Set

```text
a=1+T, b=1+U,
```

so the desired point is `(T,U)=(1,2)`.  On
`Z[a^+-1,b^+-1]`, the operators

```text
binom(a d/da,q),  binom(b d/db,q)
```

act on a Laurent monomial of weight `m` by the integer `binom(m,q)`, also
for negative `m`.  Hence all divided Euler jets preserve the Laurent
lattice.  This verifies that neither `2^(1/q)` nor `3^(1/q)` nor an
unbounded number field is needed for the coefficient jet.

It does not remove Gauss--Manin denominators arising from the hypersurface
discriminant.

## 6. Explicit toric discriminant

At a torus singularity the six term-values lie in the relation lattice.
Writing their Gale ratio as `t` gives

```text
A^2(t-1)(t+3) + b(1-2t)^2 = 0,
(1-2t)(t+3)^3 - A b^3(t-1) = 0,
A=16a.
```

Their resultant is `-A^2 b^3 Delta(A,b)`, where

```text
Delta = 256A^7 - A^6b^4 + 3136A^5b - 12A^4b^5
        +13034A^3b^2 - 48A^2b^6 + 19208Ab^3
        -64b^7 + 823543.
```

At the target `A=32,b=3`,

```text
Delta(32,3) = 9025567713591
            = 3 * 11 * 13 * 1249 * 16844371.
```

Thus a Gauss--Manin or Picard--Fuchs construction cannot simply assert that
all denominators are supported at `2,3`.  It must prove class-specific
cancellation of the four auxiliary primes.  An exact bounded search over
`K=2^k`, `3<=k<=12`, and all four circuit-sign choices finds no target
discriminant supported only at `2,3`.  A larger division-only search (no
integer-factorization assumption) covers target dominant coefficients
`A=2^i 3^j`, `1<=i<=20`, `0<=j<=12`, `A>14`, for all four sign choices and
also finds none.  These are bounded certificates, not an all-exponent no-go.

## 7. Remaining owner gate

This candidate closes more of the Mahler boundary problem than the earlier
one:

```text
TWO_STRICT_INTERIOR_PARAMETERS: YES
RATIONAL_TAME_BOUNDARY_EXTENSION: YES
LATTICE_WIDTH_ONE_JENSEN_DROP: NO
COEFFICIENT_LOG_MAHLER_HESSIAN: SPD
RADICAL_DENSE_JETS_REQUIRED: NO
```

It does not yet supply two integral weight-three classes.  The exact open
requirements are:

1. upgrade rational Steinberg extension to the required integral lattice or
   account for its torsion;
2. construct a rank-two higher normal-function/regulator owner, rather than
   two derivatives of one displayed coordinate symbol;
3. cancel or pay the index-seven comparison and the explicit discriminant
   primes in the all-place height;
4. identify the certified Hessian with that height; and
5. attach the same lattice to theta/Roy with strict normalized surplus.

Consequently

```text
MINIMAL_INTERIOR_COMPARISON_INDEX: 7
TARGET_GAUSS_MANIN_23_SMOOTH: FALSE
INDEPENDENT_WEIGHT3_REGULATOR_CLASSES: NOT_SUPPLIED
THETA_ROY_ATTACHMENT: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 8. Reproducibility

Run

```text
python computations/check_t4_sixterm_interior_tempered_gauss_manin.py
```

The checker verifies the lattice relations and optimal index, boundary face
types, non-Jensen criterion, exact constant-term SPD certificate, Euler
divided-power integrality, Gale resultant, target factorization, and the
bounded power-of-two/sign search.
