# Torsion saturation makes the Fermat complex generically exact

## 1. The torus projection

Let

```text
V=closure(projection_y(W)) subset Gm^m.
```

It is irreducible and has dimension at most `r<m`. A common zero in
characteristic zero of

```text
y_1^N-1,...,y_m^N-1
```

is exactly a point of `W` whose torus projection is torsion of order dividing
`N`.

## 2. Torsion-coset exception has rank at most one

### LEMMA 2.1

The torus projection of the distinguished point cannot satisfy two
independent torsion-character relations.

### Proof

Suppose

```text
y^a=zeta_a,  y^b=zeta_b
```

for independent integer vectors `a,b` and roots of unity. Since `y_i=exp(c_i)`,

```text
a dot c, b dot c belong to 2 pi i Q.
```

Taking a nontrivial rational combination which eliminates `2 pi i` produces
a rational linear relation among the `c_i`, contrary to their independence.
QED.

Hence if `V` is itself a torsion coset, its character codimension is at most
one. This is exactly the single period-collision direction already isolated
in `09` and `15`; it must be quotiented before the construction below.

## 3. Laurent saturation

Laurent's toric Manin--Mumford theorem states that the Zariski closure of the
torsion points of `V` is a finite union of torsion cosets contained in `V`.
After removing the possible generic rank-one torsion-coset direction, this
torsion closure is a proper closed subset

```text
Z_tor proper-subset V.
```

Choose a regular function on an affine chart,

```text
h in Qbar[V],
```

which vanishes on `Z_tor` but not at the generic point, and let `H=h(y)` on
`W`. Put

```text
W^circ=W intersect {H!=0}.
```

### THEOREM 3.1 (generic exactness, special excess)

For every positive integer `N`, the functions

```text
y_1^N-1,...,y_m^N-1
```

have no common zero on `W^circ` in characteristic zero. Consequently their
Koszul complex is contractible on the affine coordinate ring of `W^circ`.

For every sufficiently good reduction and `N=p^s(q-1)`, every
`F_q`-rational point of `W^circ` is a common zero modulo `p`, with each
function lying in the `p^s`-th power of its maximal ideal.

### Proof

A characteristic-zero common zero has torsion torus coordinates, hence maps
into `Z_tor`, where `H=0`; it is excluded from `W^circ`. The functions
therefore generate the unit ideal, which contracts the Koszul complex.

At an `F_q`-point all nonzero torus coordinates satisfy `y_i^(q-1)=1`, and

```text
y_i^N-1=(y_i^(q-1)-1)^(p^s)
```

in characteristic `p`. QED.

If the good special fiber is geometrically irreducible, Lang--Weil gives

```text
#W^circ(F_q)=q^r+O(q^(r-1/2)),
```

because deleting the fixed proper subset `H=0` changes only a lower-order
number of points.

## 4. Adding radial factors

Multiplication by `y_i^N` does not change the common-zero scheme on the
torus. Hence the Fermat--radial sections

```text
f_(i,N)=y_i^N(y_i^N-1)
```

have the same generic exactness and special-fiber excess. When the coordinates
are oriented inside the unit disk, they also have the fixed-neighborhood
complex contraction from `31` and `32`.

Thus, after torsion saturation, one complex has all three required local
properties:

1. nonzero/acyclic generic fiber;
2. large high-order special-fiber homology;
3. simultaneous exponential smallness on a positive-capacity complex
   neighborhood in the off-unit stratum.

## 5. Remaining determinant-of-cohomology calculation

The open immersion `W^circ -> W` introduces poles along `H=0`, and a
projective Koszul complex uses line-bundle twists growing with `N`. The
contracting homotopy supplied by the Nullstellensatz may also have large
degree and height. These costs must not be omitted.

The ordinary determinant of cohomology is not sufficient: excess Koszul
homology can cancel in alternating degree, as shown in
`34-koszul-cancellation-and-resultant.md`. The next object must be a
compactified, `H`-saturated Chow/Macaulay resultant of `r+1` selected
sections, or an equivalent localized intersection class.

## 6. TARGET SATURATED-RESULTANT-SLOPE

Construct a compactified saturated resultant `R_N^sat` such that:

1. it is nonzero generically by Theorem 3.1;
2. its special valuation is computed from local intersection multiplicities
   of the `q^r` closed points with order-`p^s` jets, without replacing
   those multiplicities by an alternating Koszul Euler characteristic;
3. the degree and height of saturation by `H`, boundary twists, and the
   resultant construction are smaller than the combined finite and radial
   gain;
4. its sup/resultant norm is controlled by the simultaneous
   fixed-neighborhood estimates;
5. its arithmetic product formula has the impossible sign.

Theorem 3.1 proves the generic nonvanishing and special-fiber support that
were previously only targets. The unresolved step is the local resultant
valuation and global metric calculation.
