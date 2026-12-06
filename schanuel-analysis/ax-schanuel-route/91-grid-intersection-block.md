# The first grid intersection and the six-state block

## 1. Block convention

Put `B=2L+1`.  Relation block `r` consists of radial orders

```text
rB<=q<(r+1)B.                                    (1.1)
```

Thus block zero has no relations, block one has the four first-boundary
chains proved in note 88, and the first mixed grid intersection occurs in
block two.

The grid ideal has Koszul resolution

```text
0 -> K[u,v](-2B)
  --(-P(v),P(u))-->
  K[u,v](-B)^2
  --(P(u),P(v))--> I_grid ->0.                   (1.2)
```

For `2B<=q<3B`, the left term occurs once, with residual degree less than
`B`; no higher grid syzygy is possible.

## 2. Why the nonlinear gauge transition is still invisible

The exact lower-to-upper transition of note 89 is

```text
exp(D),       D=D_1+D_2+...,
D_1=(x^3 partial_x-y^3 partial_y)/4,              (2.1)
```

where `D_m` raises binary-form degree by `2m`.  The transition is therefore
the identity on the leading grid-intersection symbol.

The intersection term in (1.2) already has frequency order `2B`.  By the
boundary-tail bound of Proposition 2.1 in note 58, the first nonidentity
symbol `D_1`, which is the `b=1` odd tail, first lifts at relation block
three.  Hence throughout block two the two gauges glue by the identity on
the associated-graded intersection packet.  No Koszul-number correction
can occur before `q=3B`.

## 3. Associated-graded homology

The identity gluing in (1.2) cancels the duplicate lower/upper component
on the overlap.  The surviving chart homology consists of:

1. the four shifts of the first-block chains

```text
QH_0,       Q(H_1-LzH_0)                         (3.1)
```

   and their reflections;
2. one new polynomial-thickening class on each chart, represented by

```text
Q^2 K_2,       K_2=H_2-binomial(L,2)z^2H_0,      (3.2)
```

   and its reflection.

Corollary 3.1 of note 73 shows that (3.2) is the only new frequency-primary
class on a chart.  The grid Koszul exactness (1.2) removes the overlap
duplicate, note 74 removes punctured-cone `H^1`, and note 64 removes any
additional rectangle-vertex class.  Therefore the associated-graded space
of active relations has dimension six at every order of block two.

## 4. Exact rank theorem

### THEOREM 4.1 -- SIX-STATE BLOCK

For every `L>=1` and every `2B<=T<=3B` before source saturation,

```text
dim Rel_L(T)=4B+6(T-2B),                          (4.1)
rank J_L(T)
 =sum_(q<T)(B+2q)-4B-6(T-2B).                   (4.2)
```

At each order `2B<=q<3B`, the new-relation quotient modulo lower radial
orders is six-dimensional.

### Proof

Sections 2--3 and convergence of the finite relation spectral sequence give
the upper bound six.  The four shifted relations (3.1) are already actual
relations.  Theorem 3.2 of note 56 constructs the two actual relations
(3.2), beginning exactly at order `2B`.  Their highest angular symbols add
the third boundary position on the lower and upper sides, so all six are
independent modulo lower radial orders.  Equality follows at each order;
summing from `T=2B`, where note 88 gives `dim Rel_L(2B)=4B`, proves
(4.1)--(4.2).

### COROLLARY 4.2 -- CENTRAL INTERVAL FOR `r=2`

At every unsaturated order `2B<=q<3B`, the coefficient image is exactly

```text
span {ell_(q,n): -L-q+3<=n<=L+q-3}.              (4.3)
```

### Proof

The central inclusion is note 84.  Its codimension is six, equal to
Theorem 4.1, so it is the full image.

## 5. Next differential

At `q=3B`, the leading transition derivation `D_1` enters and the active
deficit is predicted to jump from six to ten.  Notes 89--90 identify its
chain lift exactly.  The next task is the two-dimensional odd-sector
residue `THIRD-BLOCK-KOSZUL-RESIDUE`; no grid or gauge term remains
unspecified there.
