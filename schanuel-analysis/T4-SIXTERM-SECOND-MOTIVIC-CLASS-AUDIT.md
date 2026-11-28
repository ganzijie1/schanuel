# T4 six-term second motivic-class audit

## 0. Verdict

The elementary symbol sector does **not** supply a second independent class
for the interior-tempered six-term family.  More precisely, consider Milnor
symbols whose entries are rational constants times Laurent monomials in
`X,Y,Z`.  After tensoring with `Q`, every such unramified class is a multiple
of

```text
xi = {X,Y,Z}
```

up to a class pulled back entirely from the base field.  The latter has no
two-parameter Mahler Hessian and cannot be the missing owner.

This is a finite-sector no-go, not a no-go for the full motivic group.
Nondecomposable higher-Chow cycles involving divisors of `1-f`, a toric
polylogarithmic construction, or a relative cycle on the total family have
not been constructed or excluded.

```text
second Laurent-monomial symbol:          NO
second 2/3-decorated Laurent symbol:     NO rational unramified class
auxiliary-node exceptional tame cost:   ZERO for every such symbol
nondecomposable higher-Chow second class: OPEN
rank-two regulator/Hessian pairing:      OPEN
```

## 1. Pure monomial symbols have rank one

Let `M=Z^3` be the character lattice and write

```text
f_i = c_i X^(u_i),  c_i in Q*,  u_i in M.
```

If all `c_i=1`, multilinearity and alternation in Milnor `K`-theory give

```text
{X^u,X^v,X^w} = det(u,v,w) {X,Y,Z}.
```

Thus changing the three monomials never creates another direction; it only
multiplies the coordinate symbol by an integer.  This includes symbols made
from ratios of the six terms of `P`, because every such ratio is a rational
constant times one Laurent monomial.

## 2. One constant creates a toric-boundary obstruction

The only potentially new decomposable component has the form

```text
{c,X^u,X^v},   c in <2,3> subset Q*.
```

For a toric facet with primitive normal `n`, its tame residue is, up to the
standard sign convention,

```text
{c, X^( <n,u>v - <n,v>u )}.
```

The four primitive facet normals of the tetrahedron span `M^vee`.  The
simultaneous contraction map

```text
Lambda^2 M -> direct_sum_facets M,
u wedge v |-> ( <n,u>v - <n,v>u )_n
```

is injective.  Therefore every nonzero one-constant component has a nonzero
character residue on at least one facet.

This residue is genuinely nonzero rationally, not merely a formal exponent.
After choosing facet coordinates, the facet curve is `1+U+V=0`.  A nonzero
tangent character is `U^r V^s`; a boundary valuation at `U=0` or `V=0`
maps `{c,U^rV^s}` to a nonzero power of `c`.  Since `2` and `3` are
multiplicatively independent in `Q*/torsion`, residues decorated by them
cannot cancel unless every corresponding contraction is zero.

Hence no nonzero element of

```text
<2,3> tensor Lambda^2 M
```

extends as a rational unramified class on the toric compactification.

## 3. Two or three constants do not repair the rank

Terms with two constants factor through `K_2^M(Q)`.  The localization
sequence for `K_2(Q)` has finite residue groups, and `K_2(Z)` is torsion;
consequently

```text
K_2^M(Q) tensor Q = 0.
```

Thus `{2,3,X^u}` and all analogous two-constant terms vanish rationally.
Three-constant terms are pulled back from `Spec Q`.  Even if one retains an
integral or divisible base-field class, it is parameter-constant and cannot
produce two independent columns of the `(log a,log b)` Mahler Hessian.

Combining the three sectors proves the stated rank-one result for symbols
made only from rational constants and Laurent units.  In particular,
introducing `A=8` (or the older `A=32`), `b=3`, the six term ratios, or different monomial bases
does not define a second weight-three owner.

## 4. Auxiliary nodes are not the obstruction

At each auxiliary prime

```text
11, 13, 1249, 16844371
```

the node lies in the torus and `X,Y,Z,2,3` are all units.  Every entry
`c X^u` is consequently a unit at the centre of the semistable blow-up.
Its order on the exceptional divisor is zero, so every elementary symbol
audited here has literal zero exceptional tame residue.

This strengthens the previous rank-one node calculation, but does not
rescue the candidates: their failure occurs at the toric compactification
boundary.  Conversely, a future nondecomposable class must still be checked
at the four nodes; the present unit argument applies only when all of its
symbol entries are Laurent units near the node.

## 5. What remains genuinely open

The calculation does not compute `H_M^3(S,Q(3))`.  It excludes only its
most direct Laurent-unit subspace.  A valid second class would need an
explicit cycle rather than a Hodge-number count.  Plausible construction
spaces include:

1. a higher-Chow cycle assembled from divisors of `1-f` with cancellations
   in the full Gersten complex;
2. a toric/GKZ polylogarithmic cycle attached to the second relation
   `r2=(-1,-1,-1,-1,1,3)`; or
3. a relative class on the two-parameter total family whose specialization
   at the current target `(8,3)` is independent of `{X,Y,Z}`.

For any proposal, four tests remain mandatory: literal cycle closure,
independence in motivic cohomology, integral facet and auxiliary-node
residues, and an actual regulator pairing equal to the certified Mahler
Hessian.  The two-dimensional `H^(2,0)` bundle alone proves none of these.

## 6. Gate status

```text
PURE_LAURENT_TRIPLE_SECTOR: RANK_ONE
ONE_CONSTANT_LAURENT_SECTOR_UNRAMIFIED_KERNEL: ZERO
TWO_CONSTANT_SECTOR_OVER_Q: ZERO
BASE_FIELD_CLASSES_SUPPLY_HESSIAN: NO
ALL_ELEMENTARY_SYMBOL_AUX_NODE_TAME: ZERO
EXPLICIT_SECOND_HIGHER_CHOW_CLASS: NOT_SUPPLIED
RANK2_REGULATOR_OWNER: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproducibility

Run

```text
python computations/check_t4_sixterm_second_motivic_class.py
```

The checker reconstructs the primitive facet normals, verifies that they
span the dual character lattice, proves that their simultaneous contraction
map on `Lambda^2 Z^3` has rank three, checks the determinant reduction of a
representative monomial triple, and verifies unit/zero-tame status at all
four auxiliary nodes.
