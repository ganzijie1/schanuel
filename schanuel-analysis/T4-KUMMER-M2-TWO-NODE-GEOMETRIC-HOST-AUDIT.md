# Kummer 1-motive M(2) as a geometric host for the nodes 3 -> 6

Date: 2026-11-27

## 1. Verdict

Let

```text
M(2) = [Z -> G_m],              1 |-> 2.
```

At every odd prime this is a genuine good-reduction Kummer 1-motive.  In the
covariant homological convention its two crystalline weight grades have
Frobenius factors `1` and `p`.  In an integral basis the most general form
needed here is

```text
F = [1 c],        V = [p -c],        FV = VF = p I_2.       (1.1)
    [0 p]             [0  1]
```

Consequently both `F` and `V` have Smith form `(1,p)`.  This is real
arithmetic structure, not an artificially inserted scalar.  It nevertheless
does **not** give a corrected post-Smith gain: the return isogeny owns the
same `p`-index, and the full round trip is `pI_2`, of determinant `p^2`.

Nor does `M(2)` naturally realize the two-node Common--Roy carrier for
`3 -> 6`.  The motive remembers the quotient `6/3=2`, but forgets the common
factor `3`.  Exactly at `p=3`, where the node matrix has its only bad Smith
factor, both nodes cease to be units and passage from `(3,6)` to their ratio
requires division by that common nonunit.  Thus the equality

```text
Smith([[1,3],[1,6]]) = (1,3) = Smith(F at p=3)
```

is only a numerical coincidence.  There is no integral canonical map
identifying the two lattices.

The Kummer weight labels `(0,-2)` also do not equal either the two free Gamma
top-colour labels or the actual production grades.  Therefore `M(2)` supplies
neither the missing Gamma grade-to-top double arrows nor a two-node
Common--Roy return map.  It is a useful model of what a genuine arithmetic
`(1,p)` looks like, but not yet the geometric host required by the theta
multiplicity mechanism.

```text
KUMMER_M2_WEIGHT_GRADED_FROBENIUS: (1,p), COVARIANT
GOOD_CRYSTALLINE_PRIMES: p != 2
INTEGRAL_NODE_PAIR_COMPARISON: p != 2,3
P3_RESULTANT_OWNER_TRANSFER_TO_M2: IMPOSSIBLE INTEGRALLY
F_AND_V_SMITH: (1,p) AND (1,p)
F_V_ROUND_TRIP: p I_2
F_V_CORRECTED_GAIN: ZERO
DE_RHAM_EXTENSION_PERIOD: log(2)
CRYSTALLINE_FILTRATION_EXTENSION: log_p(2), UP TO CONVENTION
PRISMATIC_NEW_MULTIPLICITY: NONE BEYOND THE SAME F-CRYSTAL
GAMMA_GRADE_TO_TOP_DOUBLE_ARROWS: NOT SUPPLIED
TWO_NODE_COMMONROY: NOT SUPPLIED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. The three realizations

### 2.1 Hodge and de Rham realization

`M(2)` is an extension

```text
0 -> Q(1) -> M(2) -> Q(0) -> 0.                         (2.1)
```

Its weight-graded pieces have weights `-2` and `0`.  With compatible Betti
and de Rham bases a period matrix may be written

```text
[1  log(2)]
[0  2 pi i].                                           (2.2)
```

Changing conventions can change the sign or transpose of the off-diagonal
entry; it does not change the fact that `log(2)` is the extension datum.
The determinant is `2 pi i`, not a second copy of `log(2)`.  Hence the
Kummer motive geometrizes the ratio period but not the independent starting
period `log(3)`.

This is the standard 1-motive framework originating in Deligne's
[Theorie de Hodge III](https://publications.ias.edu/node/373).

### 2.2 Crystalline realization

For `p != 2`, the section `2` belongs to `Z_p^x`, so the Kummer 1-motive has
good reduction.  Its covariant crystalline realization is an extension of
an etale weight-zero line by a multiplicative weight-minus-two line.  The
graded Frobenius is

```text
gr^W(F) = diag(1,p).                                    (2.3)
```

The extension can produce an upper-right integral entry `c`, giving (1.1),
without changing the Smith form because the upper-left entry is one.
Over `Q_p`, the distinct eigenvalues split the Frobenius module.  The Kummer
class remains visible in the Hodge filtration; in a Frobenius-split basis,

```text
Fil^0 = Q_p (e_0 + log_p(2) e_T),                       (2.4)
Fil^1 = 0,              Fil^-1 = D,
```

up to the sign chosen for the Kummer class.  The shear taking `e_0` to
`e_0 + log_p(2)e_T` has determinant one.  The logarithm is therefore an
extension/filtration datum, not an extra finite Smith factor.

Andreatta--Barbieri-Viale construct crystalline realizations of Deligne
1-motives and prove comparison with de Rham realizations of liftings:
[Crystalline realizations of 1-motives](https://arxiv.org/abs/math/0302161).

In a contravariant convention the toric eigenvalue is displayed as `p^-1`.
That is the dual normalization of (2.3), not a different arithmetic result.
All finite ledgers in this report use the covariant convention.

### 2.3 Prismatic realization

At an odd prime, the associated `p`-divisible object is an extension of the
etale part `Q_p/Z_p` by the multiplicative part `mu_(p^infinity)`.  Prismatic
Dieudonne theory attaches the corresponding admissible prismatic crystal;
its crystalline specialization recovers the same etale/multiplicative
Frobenius grades.  Before specialization the nonunit is represented by the
prism ideal, and after crystalline specialization by `p`.  These are two
descriptions of one factor, not two multiplicities that may be multiplied.

The relevant primary correspondence is Anschutz--Le Bras,
[Prismatic Dieudonne theory](https://arxiv.org/abs/1907.10525).

At `p=2`, the ordinary integral model is not a good-reduction Kummer
1-motive because `2` is not a unit.  A logarithmic object can be studied,
but that changes the category and requires explicit log structure.  The
appropriate theory is exemplified by Wurthen--Zhao,
[Log prismatic Dieudonne theory for log p-divisible groups](https://arxiv.org/abs/2310.15732).
No `p=2` ordinary-prismatic gain is used here.

## 3. Exact F/V and isogeny ledger

From (1.1), direct multiplication gives

```text
det(F)=p,        det(V)=p,        det(FV)=p^2.          (3.1)
```

Since each matrix contains a unit entry,

```text
SNF(F)=(1,p),    SNF(V)=(1,p),    SNF(FV)=(p,p).       (3.2)
```

The inverse of `F` has a `1/p` denominator on the toric line.  Thus any use
of `F` as a forward multiplicity lift must either:

1. return using `V`, paying one `p`-index; or
2. invert `F`, paying a denominator `p`; or
3. saturate the image, removing the apparent index.

In every case the corrected finite gain is zero.  The archimedean ledger is
consistent: the full scalar return `pI_2` has determinant norm `p^2`, exactly
matching the two finite `p` valuations.  Iteration scales both costs by the
same depth and cannot create a strict product-formula advantage.

This distinguishes the present result from a merely formal `pI_2`: here the
operator is geometrically forced, but its forced inverse/return cost is also
geometrically forced.

## 4. Good-prime and node table

```text
prime       M(2) ordinary good?     3,6 in Z_p^x?     consequence
-----       -------------------     -------------     -----------
p=2         no                      no                needs log geometry
p=3         yes                     no                node resultant is bad;
                                                    ratio extraction divides 3
p>=5        yes                     yes               comparison is integral,
                                                    but node determinant 3 is a unit
```

The node evaluation matrix is

```text
N = [1 3],        det(N)=3,        SNF(N)=(1,3).       (4.1)
    [1 6]
```

It has rank one modulo `3` and rank two modulo every other prime.  Meanwhile
`M(2)` is good at `3`, but its construction has already replaced `(3,6)` by
`6/3=2`.  That quotient is valid over `Q_3`, yet it is not a morphism of the
integral two-node `G_m` model because `3` is not invertible.  Consequently:

```text
p=3:  the Smith shapes match, but the integral comparison map is absent;
p>=5: the comparison is integral, but the node Smith factor is a unit.
```

There is no prime at which both the nonunit node defect and an integral
identification with the ratio motive coexist.

## 5. Failure of the Gamma and Common--Roy interfaces

The three candidate two-dimensional objects have different types:

```text
Kummer weights:             (0,-2)
Gamma free top colours:     ((2,0,0),(2,1,0))
actual production grades:   ((0,0,0),(1,0,0)).         (5.1)
```

Equal rank does not define a based chain map.  `M(2)` provides no canonical
maps from either Gamma top colour to either production grade.  It also does
not contain:

```text
the starting node 3 or period log(3);
the additive shift U;
the selected auxiliary polynomial P_N;
the descended relation G;
the D-jet/multiplicity conditions;
the Common--Roy endpoint norm;
the saturated rank-two return to that endpoint.
```

Hence it cannot by itself instantiate the multi-level theta principle.  The
RH-inspired methodological point remains useful: a successful theta lift
must be carried by one common geometric object through forward map,
multiplicity amplification, and return.  The audit shows precisely why a
ratio-only Kummer object is too small: it quotients out the common factor
whose bad-prime defect the two-node construction needs to control.

A future bridge would have to construct, rather than postulate, a functorial
object with all four maps

```text
node lattice -> Kummer/prismatic realization
Gamma quotient -> the same integral realization
production grades -> its two weight grades
realization -> Common--Roy endpoint, with saturated return.             (5.2)
```

The determinant, denominators, local bad-prime set, and archimedean norms of
every arrow in (5.2) must be charged.  Until such a bridge exists, the
Kummer `(1,p)` is diagnostic evidence, not a Schanuel multiplicity theorem.

## 6. Reproduction

Run

```text
python computations/check_t4_kummer_m2_two_node_host.py
```

The checker verifies exactly:

```text
good primes for M(2) and for the integral node pair;
FV=VF=pI_2 for arbitrary integral extension entry c;
Smith(F)=Smith(V)=(1,p) and Smith(pI_2)=(p,p);
the filtration and complex-period shears;
det(N)=3, Smith(N)=(1,3), and rank(N mod 3)=1;
the p^2 round-trip determinant cost;
the mismatch among Kummer, Gamma-top, and production-grade labels.
```

