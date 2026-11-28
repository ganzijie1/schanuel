# T4 six-term coordinate-symbol vanishing-cycle audit

## 0. Verdict

For the unique currently supplied coordinate symbol

```text
xi = {X,Y,Z},
```

the local motivic Picard--Lefschetz projection is zero at each of the four
auxiliary nodal primes

```text
11, 13, 1249, 16844371.
```

This is stronger than observing that the fixed complex unit-torus cycle
does not meet a node.  At every finite-field node, `X,Y,Z` are all units.
After blowing up the node, their orders along the exceptional divisor are
therefore all zero, and the Milnor `K_3` tame boundary is literally zero.
Equivalently, the existing coordinate symbol has no local motivic
singularity invariant in the vanishing-cycle direction.

The result is rank one only.  The family still has no two explicitly
defined independent classes.  It also does not by itself identify the
motivic extension with an integral log-crystalline regulator class.  Thus
the four nodal primes have been removed from the **local tame return of the
one coordinate symbol**, not from the full Gauss--Manin system and not yet
from a rank-two all-place height.

```text
coordinate-symbol nodal tame residues:      ZERO
coordinate normal-function PL singularity:  ZERO
full GM vanishing monodromy:                NONZERO
second independent class:                   NOT DEFINED
integral log-crystalline comparison:         NOT SUPPLIED
rank-two owner gate:                         OPEN
```

## 1. Exact node coordinates

Write the six term-values in support order as

```text
w_i = t*r1_i + r2_i,
r1 = ( 0, 0, 0, 1,-2,1),
r2 = (-1,-1,-1,-1, 1,3).
```

The four boundary term-values recover the torus coordinates:

```text
X = -1,
Y = (1-t)^-1,
Z = (1-2t)/32.
```

Exact finite-field gcd and substitution give:

| `p` | `t` | `X` | `Y` | `Z` |
|---:|---:|---:|---:|---:|
| 11 | 0 | 10 | 1 | 10 |
| 13 | 3 | 12 | 6 | 10 |
| 1249 | 123 | 1248 | 1034 | 812 |
| 16844371 | 7247998 | 16844370 | 4394635 | 12706665 |

Every entry `X,Y,Z` is nonzero.  Direct substitution verifies

```text
P = X*dP/dX = Y*dP/dY = Z*dP/dZ = 0 mod p
```

at each displayed point.  The preceding Gauss--Manin audit already proves
that the logarithmic Hessian is nonsingular and that each discriminant
factor occurs to order one.

## 2. Exact exceptional-divisor tame boundary

Let `R` be the local ring of the arithmetic total space at one of these
nodes.  Since the discriminant valuation is one and the quadratic Hessian
is nonsingular, the degeneration is an ordinary transverse nodal
degeneration.  On a blow-up or an etale semistable resolution, let `E` be
the exceptional divisor.

Each coordinate has nonzero residue at the centre of the blow-up.  Hence it
remains a unit near `E` and

```text
ord_E(X)=ord_E(Y)=ord_E(Z)=0.
```

For a divisorial valuation, the Milnor tame boundary is

```text
partial_E {f1,f2,f3}
 = sum_i (-1)^(i-1) ord_E(fi)
   {bar(f1),...,omit bar(fi),...,bar(f3)}.
```

All three coefficients vanish, so

```text
partial_E {X,Y,Z} = 0
```

integrally at every auxiliary prime.  No inversion of `11`, `13`, `1249`,
or `16844371` is needed for this local boundary calculation.

This conclusion is compatible with, but logically different from, the
facet calculation.  At the toric compactification boundary the coordinate
functions do have zeros or poles and a 2-primary Steinberg residue remains.
At the four interior torus nodes all three functions are units, so the
exceptional tame residue is exactly zero rather than merely 2-torsion.

## 3. Picard--Lefschetz projection over the complex local model

Near a complex ordinary node with nonzero coordinate values, choose a small
analytic ball avoiding all coordinate divisors.  Single-valued branches of

```text
log X, log Y, log Z
```

exist on that ball.  The local regulator representative of `{X,Y,Z}` is
therefore smooth and bounded.  On nearby smooth fibres, the vanishing
two-sphere collapses to the node.  Its regulator integral tends to zero.
Since the local singularity invariant is flat/discrete, it is zero.

The same conclusion is encoded algebraically by the exceptional tame
boundary above: the normal function attached to `xi` has no motivic
Picard--Lefschetz singularity at these nodal divisors.

This does **not** say that the full Gauss--Manin monodromy is zero.  The
ordinary node has a nonzero vanishing class and Picard--Lefschetz acts
nontrivially on full middle cohomology.  It says only that the one supplied
motivic class has zero projection to the corresponding singularity
quotient.

## 4. Finite-prime versus fixed complex torus

Three statements must remain separate:

1. The complex unit-torus period at `(32,3)` is safe because `|P|>=25` on
   that cycle.  This is an Archimedean fixed-cycle statement.
2. The symbol `{X,Y,Z}` has zero exceptional tame boundary at each nodal
   auxiliary prime.  This is an integral local motivic statement.
3. An integral syntomic/log-crystalline regulator comparison through the
   semistable model has not been constructed.  Zero tame boundary is a
   necessary local input, but it does not identify Frobenius lattices,
   monodromy filtrations, or integral height normalizations.

In particular, the lack of p-adic convergence of the dominant-monomial
constant-term series at odd `p` is not repaired merely by this tame-symbol
calculation.  A semistable regulator realization is still required.

## 5. Why this does not yet give rank two

There is presently one motivic class:

```text
xi = {X,Y,Z} in H_M^3(S,Q(3))
```

(or its integral/localized version when all compactification residues are
accounted for).  Differentiating its regulator with respect to `a` or `b`
produces different infinitesimal period directions, but it does not define
two independent motivic classes.  Two Hessian columns are not two owners.

The minimum missing data are explicit cycles

```text
xi_1, xi_2 in H_M^3(S,Q(3))
```

such that:

1. their classes are linearly independent in the required integral or
   localized lattice;
2. every toric-facet residue is controlled integrally;
3. each of their exceptional tame residues vanishes at all four auxiliary
   nodes;
4. their regulators form the claimed rank-two Hessian/height matrix; and
5. the same lattice admits an integral semistable/syntomic realization and
   a theta/Roy return map.

The current audit proves item 3 only for `xi={X,Y,Z}`.

## 6. Gate status

```text
COORDINATE_K3_AUX_NODE_TAME: ZERO
COORDINATE_K3_PL_SINGULARITY: ZERO
COORDINATE_K3_ODD_AUX_PRIME_LOCALIZATION_COST: ZERO
FULL_GAUSS_MANIN_AUX_NODE_MONODROMY: NONZERO
SUPPLIED_INDEPENDENT_CLASSES: 1
SECOND_CLASS: NOT_DEFINED
RANK2_REGULATOR_OWNER: NOT_SUPPLIED
LOG_CRYSTALLINE_INTEGRAL_RETURN: NOT_SUPPLIED
THETA_ROY_ATTACHMENT: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 7. Reproducibility

Run

```text
python computations/check_t4_sixterm_coordinate_symbol_vanishing_cycle.py
```

The checker reconstructs every node coordinate, verifies that all three
coordinates are units, substitutes them into `P` and all three logarithmic
derivatives, checks simple discriminant valuation, and certifies the zero
exceptional tame coefficients.  It also keeps the missing second class and
integral log-crystalline comparison explicit.
