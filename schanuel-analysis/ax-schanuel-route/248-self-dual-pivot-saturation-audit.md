# Self-dual pivot saturation: local theorem and global height gap

## 1. The exact integral lemma

Let `R` be a discrete valuation ring, let `E` be a finite free `R`-module,
and suppose that

```text
< , > : E x E -> R                                           (1.1)
```

is a perfect pairing. Let

```text
F_0 subset F_1 subset E                                    (1.2)
```

be saturated direct summands with ranks differing by one, and put

```text
F_i^perp={x in E : <F_i,x>=0}.                              (1.3)
```

### THEOREM 1.1 -- OPPOSITE QUOTIENTS PAIR PRIMITIVELY

There is a perfect pairing of free rank-one `R`-modules

```text
(F_1/F_0) x (F_0^perp/F_1^perp) -> R.                      (1.4)
```

In particular, the first-survival quotient has no hidden elementary
divisor at this height-one prime.

### Proof

Because `F_0` and `F_1` are saturated over a DVR, they and their quotients
are free. Perfectness identifies `E` with `E^*`. Dualizing

```text
0 -> F_0 -> F_1 -> F_1/F_0 -> 0                            (1.5)
```

and using the two restriction maps from `E^*` gives

```text
(F_1/F_0)^* = F_0^perp/F_1^perp.                           (1.6)
```

All modules in (1.5) are free, so there is no `Ext^1` term. Equation
(1.6) is induced by the original pairing. QED.

The same statement holds for reflexive modules over a normal domain after
localizing at every height-one prime. The resulting pairing extends
uniquely between the reflexive hulls. Codimension-two torsion cannot
change this divisorial assertion.

## 2. Application to the curvilinear Gorenstein factor

The active normal algebra

```text
A_T=R[z]/(z^T)                                              (2.1)
```

has the unimodular socle pairing

```text
<z^i,z^j> = 1 if i+j=T-1, and 0 otherwise.                 (2.2)
```

Thus, after the explicit normal and frame divisors have been removed, any
saturated first-survival flag in the finite pointed Rees module has a
primitive opposite quotient at every height-one prime. The tensor
Pascal/Stirling gauges of notes 235, 237, and 241 preserve the relevant
reverse pivot because their associated-graded matrices are triangular
with unit diagonal.

### COROLLARY 2.1 -- NO UNSEEN FINITE-PRIME SMITH FACTOR

The terminal quotient in notes 244--247 acquires no additional finite-
prime elementary divisor from the curvilinear Gorenstein block itself.
Any remaining height loss must come from the global realization of the
opposite quotient or from the explicit frame, normal, and boundary
divisors.

This proves the local part of Target 4.1 in note 245.

## 3. Why this does not yet prove the pointed height bound

Primitive duality is not a maximum-slope estimate. For example, over
`Z` take the hyperbolic lattice

```text
E=Z e_1 + Z e_2,       <e_1,e_2>=1,                        (3.1)
```

and at the archimedean place give `e_1,e_2` dual norms

```text
||e_1||=exp(-N),       ||e_2||=exp(N).                     (3.2)
```

The pairing is perfect at every finite prime and metrically self-dual;
the total Arakelov degree is zero. Nevertheless the two opposite lines
have slopes `N` and `-N`. Letting `N` grow shows that neither local
primitive pairing nor total determinant cancellation bounds the positive
line.

Equivalently, an integral unitriangular change of basis can have an
arbitrarily large archimedean entry. Its pivot minor remains a unit while
the corresponding primitive line has arbitrarily large height. Hence
Theorem 1.1 plus note 245 cannot, by themselves, imply (3.2) of note 244
or (4.1) of note 247.

## 4. The remaining global theorem

### TARGET 4.1 -- BOUNDED GLOBAL OPPOSITE-PIVOT REALIZATION

Construct the opposite quotient in Theorem 1.1 inside a fixed arithmetic
Newton/Hasse coefficient lattice, compatibly with determinant of
cohomology, such that its archimedean operator norm and all explicit
vertical divisors are bounded by

```text
O_W(U log(U+2)+V log(V+2)+T+log(S+1)).                     (4.1)
```

For the toric cylinder replace `W,U` by `Y,0`. The construction must
commute with:

1. saturation of the global row image;
2. passage from the sheafwise Rees complex to cohomology;
3. the opposite Gorenstein flag; and
4. the tensor reverse-pivot comparison of note 237.

The crucial point is item 2. A height-one unit pivot in a sheaf complex
need not select a bounded global cohomology vector. Arithmetic Serre
duality identifies the opposite cohomology line, but without a bounded
Newton/Hasse representative this is again only symmetric duality and
gives no one-sided slope estimate.

### REDUCTION 4.2

Target 4.1, together with Theorem 2.1 of note 245, implies Reduction 3.1
of note 244 and the toric pointed-height target of note 247. The product
formula arguments in those notes then exclude respectively the
noncharacteristic and additive-cylinder branches.

## 5. Status

The finite-prime saturation part is proved. The global archimedean
opposite-pivot realization remains open. Therefore self-duality has
narrowed the last obstruction but has not yet completed the Schanuel
argument.
