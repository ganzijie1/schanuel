# REMBT varying-`q/T` edge maps from divided powers and Mahler operators

## 0. Outcome

The zero-map theorem for adjacent endpoint inclusions does **not** extend to
all natural operators.  There is a genuine diagonal lowering candidate:

```
D : C(q+1,T+1) --> C(q,T),                            (0.1)
```

where `D=d/dx`.  In divided-power coordinates `x^m/m!`, this is the integral
shift `x^m/m! |-> x^(m-1)/(m-1)!`.  It lowers Hasse depth, degree, and every
endpoint subcomplex compatibly.  It therefore induces a rational (indeed
integral at the raw polynomial-lattice level) map on relative edge complexes.

This map is not categorically forced to vanish: on the degree-filtration
prototype it is an isomorphism between adjacent one-dimensional edge pieces.
Thus a blanket no-go is false.

What remains unproved is exactly the REMBT content: the induced map on the
**actual** terminal `H_1` may be zero or nonprimitive; no strict coherent
marked cycles are known; derived specialization can add Tor error; the full
higher-Fitting shift is unknown; and normalizing nonunit edge multipliers can
accumulate an uncontrolled denominator.  Hence `RE-1` has a concrete
chain-level candidate on a diagonal `(q,T)` path, while `RE-2--RE-5` remain
open or partial.

## 1. Actual raw complexes and notation

For fixed node count `B`, write

```
P(q,T)=I_B^q(T),
P+(q,T)=I_(B+1)^q(T),
W(q,T)=sum_(1<=k<=T) Delta^k P(q,T),
N(q,T)=W+(q,T)+L_T D(P(q,T)),                         (1.1)
```

where `L_T=lcm(1,...,T)`, `W+` uses `P+`, and `D=d/dx`.  Put

```
C(q,T)=[N(q,T)-->W(q,T)],
R(q,T)=C(q,T)/C+(q,T).                                (1.2)
```

The notation suppresses the fixed `B,p`.  Saturated relations are

```
Nbar(q,T)=sum_(j>=0) Delta^j N(q,T).                  (1.3)
```

## 2. Divided-power derivative theorem

### Theorem 2.1 (diagonal raw chain map)

Ordinary differentiation defines compatible maps

```
D:P(q+1,T+1)  --> P(q,T),
D:P+(q+1,T+1) --> P+(q,T),                            (2.1)
```

and a chain map

```
D_C:C(q+1,T+1) --> C(q,T).                            (2.2)
```

It preserves the endpoint subcomplex and therefore induces

```
tau_D:R(q+1,T+1) --> R(q,T).                          (2.3)
```

It also satisfies

```
D(Nbar(q+1,T+1)) subset Nbar(q,T).                   (2.4)
```

### Proof

For Hasse derivatives,

```
(Df)^[i](a)=(i+1) f^[i+1](a).                        (2.5)
```

Thus integrality of source jets `0<=i<q+1` implies integrality of target
jets `0<=i<q`.  Degree drops by one, proving (2.1).  The same argument holds
after adding the endpoint.

The operators `D` and `Delta` commute.  Therefore `D` sends every
`Delta^k P(q+1,T+1)` into `Delta^k P(q,T)`; the top `k=T+1` term maps to zero
because `Delta^(T+1)f` is constant.  Hence it preserves `W` and `W+`.

For the derivative relation,

```
D(L_(T+1) Df)
 = (L_(T+1)/L_T) L_T D(Df),                          (2.6)
```

and `L_T` divides `L_(T+1)`.  Since `Df in P(q,T)`, (2.6) belongs to the
target relation lattice.  This proves (2.2) and (2.3).  Finally `D` commutes
with every power of `Delta`, so (2.4) follows.  QED.

### Important qualification

Theorem 2.1 proves preservation of the displayed raw/saturated relation
lattices.  It does not prove that `H_1(tau_D)` is nonzero on the actual
terminal primary component.  The exact finite test is

```
there exists w in Z_1(R(q+1,T+1)) with
Dw notin B_1(R(q,T)).                                 (2.7)
```

Primitivity requires the stronger condition that the marked coordinate of
`Dw` be a unit at every active prime.

### Finite active-range screen

An exact screen using the existing Hasse determinantal residual routine found
no diagonal pair with both terminal residuals positive in

```
p in {2,3,5},  2<=B<=8,  2<=q<=10,
2<=T<min(floor(qB/2),40).                              (2.8)
```

Thus in this bounded half-rank box, the chain map (2.3) has no pair of
nonzero terminal marked lines to transport strictly.  This is finite evidence,
not an all-parameter theorem.  Outside the half-rank cutoff, pairs with both
residuals positive do occur (for example `(q,B,T,p)=(4,3,10,2)`), so the
absence in (2.8) is not a categorical vanishing statement.

## 3. Why the categorical inclusion no-go does not apply

Let `F_T` be the free divided-power lattice with basis

```
1,x,x^2/2!,...,x^T/T!.
```

Its top degree edge is `E_T=F_T/F_(T-1)`.  Differentiation gives

```
D:E_(T+1) --> E_T,        [x^(T+1)/(T+1)!] |-> [x^T/T!],  (3.1)
```

an integral isomorphism.  In contrast, the inclusion map
`F_T/F_(T-1)-->F_(T+1)/F_T` is zero.  The previous categorical no-go applies
to maps induced by filtration inclusions; a lowering operator has degree
`-1` and is a different kind of morphism.

The existence of (3.1) proves only that nonzero relative transition is
possible.  It does not identify the actual REMBT edge group with the free
degree edge.

## 4. Mahler difference and node loss

In the Mahler basis,

```
Delta binom(x,m)=binom(x,m-1).                        (4.1)
```

Thus `Delta` is another integral lowering operator and is nonzero on free
Mahler degree edges.  On Hasse-window lattices, however,

```
(Delta f)^[i](a)=f^[i](a+1)-f^[i](a).                (4.2)
```

To control the last target node one needs one additional source node.  The
honest mapping type is therefore

```
Delta:I_(B+1)^q(T+1) --> I_B^q(T),                   (4.3)
```

not `I_B^q(T+1)-->I_B^q(T)`.  It changes the node window as well as `T` and
does not by itself give a fixed-`B` varying-`q/T` tower.  Iterated differences
lose one node per step.  Restoring the node by translation or inclusion puts
one back in the endpoint subcomplex and recovers the zero-map obstruction.

Thus Mahler difference is a valid nonzero associated-graded supplier, but it
requires a moving-node REMBT path and a new proof that the chosen edge class
survives all relation and saturation quotients.

## 5. Restriction, truncation, and trace

### 5.1 Jet restriction

For fixed `T`, forgetting the top jet is the inclusion

```
P(q+1,T) subset P(q,T).                               (5.1)
```

It induces a map of relative complexes, but it is eventually constant for
`q>T` and is not generally surjective.  The audited example
`(q,B,T,p)=(7,7,23,2)` has zero source `2`-primary repaired owner and target
`(Z/2)^8`.  Restriction therefore cannot be the required strict marked
control map uniformly.

### 5.2 Degree truncation

Coefficient truncation is not a map on the Hasse-integral lattices.  The
existing `q=3->4, B=4, T=4->8` counterexample has a polynomial integral at
all required source jets whose degree-four truncation takes value `-7/8` at
`1`.  Hence truncation fails before relative homology is formed.

### 5.3 Translation trace

Let `E f(x)=f(x+1)` and

```
Tr_h=1+E+...+E^(h-1).                                 (5.2)
```

Translations are unipotent on either power or Mahler degree filtrations, so
on every top associated-graded line

```
gr(Tr_h)=h.                                          (5.3)
```

At a prime `p|h`, integral trace is nonprimitive and can kill a mod-`p`
marked line.  Normalized trace `h^(-1)Tr_h` restores the graded identity only
as a rational map and charges at least `v_p(h)` to `RE-5`.  Along a tower the
charge is the valuation of the product of the normalizing degrees.  Trace is
therefore not a free repair of strictness.

## 6. Distribution duals and derived base change

The Mahler pairing identifies continuous distributions with compatible
moment functionals on the basis `binom(x,m)`.  Under this pairing, difference
and translation have adjoint operators on distributions.  This reverses
arrows but does not change whether the chain map preserves the relation
subcomplex.

There is an additional torsion warning.  The ordinary `Z_p`-linear dual does
not see a finite edge class:

```
Hom_(Z_p)(Z/p^a,Z_p)=0.                               (6.1)
```

One must use a Pontryagin/Matlis target such as `Q_p/Z_p`, or retain the
derived dual.  For a two-term complex the universal-coefficient sequence has
an `Ext^1` term; discarding it can turn the terminal torsion edge into zero.

Likewise, specialization of (2.3) must be derived.  Tensoring the marked
cycle sequence with a residue layer produces the Tor control error from
`RE-3`.  A chain map before specialization does not imply injectivity of its
marked image after specialization.

## 7. REMBT `RE-1--RE-5` ledger

### `RE-1`: rational edge correspondence

**PARTIAL / CHAIN-LEVEL CONSTRUCTED.**  The diagonal derivative map (2.3) is
an integral chain correspondence on the displayed raw complexes and is
compatible with `Delta`-saturation.  Mahler difference supplies a second
candidate on a path that also lowers the node window.  Nonzero action on the
actual terminal `H_1` is not proved uniformly.

### `RE-2`: strict marked cycles

**OPEN.**  If actual cycles can be chosen with

```
D e_(q+1,T+1)=u_(q,T)e_(q,T),                        (7.1)
```

strictness requires every `u_(q,T)` to be a unit, or rational normalization
by its inverse.  Neither a determinant section nor the free divided-power
basis chooses the actual terminal cycles.

### `RE-3`: saturation and Tor control

**PARTIAL.**  Equation (2.4) proves saturation compatibility for the
derivative map.  Exact Tor control after each specialization remains open.
Distribution dualization must retain the torsion `Ext` term.

### `RE-4`: marked higher-Fitting shift

**OPEN.**  One must verify at every active localization

```
Ann(e)=Fitt_0(H_1):Fitt_1(H_1),
Fitt_k(H_1/Se)=Fitt_(k+1)(H_1) for all k.             (7.2)
```

Neither (2.3) nor nonvanishing in the free degree model implies (7.2).

### `RE-5`: final primitive denominator owner

**OPEN.**  The raw derivative map has denominator one in divided-power
coordinates.  But strict normalization in (7.1), normalized traces, basis
conversion, and primitive-content cancellation all contribute to the final
consumer denominator.  The required bound remains

```
log D_N^cons <= N^(52/15+o(1)).                       (7.3)
```

It must be proved after cancellation, not inferred from one-step
integrality.

## 8. Minimal additional structure

The smallest package that upgrades Theorem 2.1 to `RE-1--RE-5` is:

```
QT-E1  an actual terminal cycle e_(q,T), not only a determinant scalar;
QT-E2  a proof that D sends it to a unit multiple of the preceding cycle;
QT-E3  a perfect torsion pairing or derived dual retaining Ext/Tor;
QT-E4  uniform marked higher-Fitting certificates for the derivative image;
QT-E5  one global owner for products of normalization and basis denominators.
```

If `QT-E2` fails by a nonunit infinitely often, strict integral marking is
impossible along that path.  Rational normalization is still possible, but
its accumulated valuation is then an unavoidable lower bound for `RE-5`.

## 9. Status

```
DIVIDED_POWER_DIAGONAL_RAW_CHAIN_MAP             PROVED
DERIVATIVE_DELTA_SATURATION_COMPATIBILITY        PROVED
FREE_DEGREE_EDGE_TRANSITION_NONZERO              PROVED
ACTIVE_HALFRANK_DIAGONAL_POSITIVE_PAIR_BOUNDED    NONE_FOUND
CATEGORICAL_ZERO_FOR_ALL_NATURAL_OPERATORS       FALSE
MAHLER_DIFFERENCE_NEEDS_NODE_LOSS                 PROVED
JET_RESTRICTION_UNIFORM_STRICT_CONTROL            FALSE
DEGREE_TRUNCATION_PRESERVES_HASSE_LATTICE        FALSE
INTEGRAL_TRACE_PRIMITIVE_AT_P_DIVIDING_DEGREE     FALSE
REMBT_RE1                                         PARTIAL_CHAIN_MAP
REMBT_RE2                                         OPEN
REMBT_RE3                                         PARTIAL_SATURATION_ONLY
REMBT_RE4                                         OPEN
REMBT_RE5                                         OPEN
SCHANUEL_PROVED                                   FALSE
```
