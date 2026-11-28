# Canonical Roy orbit degree bound: quantifiers and irregular-Hodge audit

Date: 2026-11-29

## 0. Verdict

The previously proposed statement

```text
CanonicalRoyOrbitDegreeBound:
  deg_hat(det O_Roy, Hardy at infinity, A_fin at finite places)=o(nU)
                                                                  (0.1)
```

cannot be an unconditional theorem about the universal exponential
connection.  Every input on the left side of (0.1) is already available
without assuming failure of Schanuel, and the exact same adelic line has

```text
deg_hat >= nU+(2rT-r^2)log p-o(nU).                 (0.2)
```

Thus (0.1) for all Roy-small origin packets would contradict the
unconditional Waldschmidt auxiliary-function theorem, not merely exclude a
Schanuel counterexample.

The logical correction is a **counterexample-relative degree drop**.  If a
point `x=(y_1,...,y_l,exp y_1,...,exp y_l)` had transcendence degree `<l`,
its relation ideal would have to construct an additional based morphism or
exact complex which:

```text
* acts on the already-selected Waldschmidt orbit;
* commutes with the literal Hardy realization and literal A_fin/T2 map;
* has a zero estimate proving the needed injectivity/nonvanishing;
* has total finite, Archimedean, saturation and anomaly height o(nU);
* yields deg_hat(L_Roy)<=o(nU) for that same L_Roy.   (0.3)
```

Together with (0.2), (0.3) would prove Schanuel by contradiction.  Merely
postulating (0.3) under `trdeg<l` is logically equivalent to the missing
Schanuel/Roy exclusion.  It becomes a useful intermediate theorem only
after the relation-to-determinant morphism and all its height estimates are
constructed independently.

Exponential `D`-modules and irregular Hodge theory correctly geometrize the
functions `z^a e^(jz)`, their Stokes data, twisted de Rham cohomology and
rapid-decay periods.  They do not supply (0.3): the irregular Hodge
filtration is not a Hermitian norm; the natural period pairing is a
rapid-decay integral, not the literal fixed-circle Hardy metric; and the
`P`-dependent truncated Krylov plane is not a `D`-submodule.  At the finite
side, the truncated-log/Hasse map `A_fin` is not a Frobenius or de Rham
realization of that connection.

Arakelov determinant, Quillen/Deligne formulae and Bost slopes remain exact
bookkeeping mechanisms.  With the literal metrics, their comparison or map
height contains the large quantity in (0.2).  Removing it by changing the
metric violates the literal-Hardy requirement; hiding it in analytic
torsion or an anomaly term only renames the missing estimate.

```text
WALDSCHMIDT ROY-SMALL P:                             UNCONDITIONAL
EXACT ORIGIN ORDER AND DERIVATIVE-ORBIT RANK:        UNCONDITIONAL
ADAPTIVE PRIME AND NONZERO A_fin:                    UNCONDITIONAL
EXACT A_fin DEPTH 2rT-r^2:                           UNCONDITIONAL
HARDY OWNER AND LARGE ADELIC DEGREE:                 UNCONDITIONAL
LOW-TRDEG RELATION IDEAL:                            SCHANUEL-FAILURE INPUT
UNIVERSAL D-MODULE DEGREE UPPER o(nU):               IMPOSSIBLE
IRREGULAR HODGE FILTRATION EQUALS HARDY METRIC:      FALSE
RAPID-DECAY PERIOD EQUALS LITERAL HARDY METRIC:      NOT SUPPLIED
QUILLEN/DELIGNE AUTOMATIC UPPER BOUND:                FALSE
BOST SLOPE WITHOUT RELATION MAP:                     TAUTOLOGICAL
CORRECTED TARGET:                                    COUNTEREXAMPLE-RELATIVE DEGREE DROP
SCHANUEL PROVED:                                     FALSE
```

## 1. Quantifier audit

Fix active parameters satisfying the Waldschmidt size inequalities.  The
dependencies are as follows.

### 1.1 Unconditional analytic seed

Waldschmidt's auxiliary-function theorem supplies a nonzero

```text
P_N in Z[Z,W],
deg_Z P_N<=A,       deg_W P_N<=B,       H(P_N)<=exp(Delta),
sup_(|z|<=R)|P_N(z,e^z)|<=exp(-U).      (1.1)
```

This is an unconditional Dirichlet/Siegel-lemma construction.  It does not
assume an algebraic relation among any selected logarithms.  Roy uses this
unconditional sequence in the reverse implication of his criterion.

At the origin,

```text
f_N^(k)(0)=(D^kP_N)(0,1) in Z.                      (1.2)
```

Cauchy plus integrality forces exact vanishing through the Lambert-W
boundary, in particular through `U^(1-o(1))`.  Since `P_N!=0` and `e^z` is
transcendental over `C(z)`, `f_N` is not identically zero.  Its exact order
`nu` is therefore finite and satisfies the required lower bound.  No
Schanuel hypothesis appears.

### 1.2 Unconditional derivative and finite owners

For `n=2r<=nu+1`, the columns

```text
P_N,DP_N,...,D^(n-1)P_N                             (1.3)
```

are linearly independent because their substituted functions have distinct
orders `nu,nu-1,...,nu-n+1`.  The high-precision clean/deep triangularity,
the nonzero Hasse Wronskian, and the single-prime selection depend only on
this exact-order packet.

After the declared clearing, only finitely many primes are bad.  The proven
large prime pool supplies a `p` avoiding the residual determinant.  Thus the
literal two-channel matrix is full rank and

```text
v_p(det A_fin)=2rT-r^2.                             (1.4)
```

The prime may depend on `P_N`; this adaptivity does not introduce a
Schanuel assumption.  The attachment to the actual repeated-T2 lines is
also an integral finite construction.

The Hardy column exterior and the Wronskian-Hardy metric are nonzero and
Roy-small on the same orbit.  Consequently the common adelic line and the
lower bound (0.2) are unconditional, subject only to the already-stated
parameter and prime-selection hypotheses.

### 1.3 The first counterexample-dependent datum

For a proposed Schanuel counterexample, one additionally has

```text
trdeg_Q Q(y_1,...,y_l,e^(y_1),...,e^(y_l))<l,       (1.5)
```

and hence a positive-codimension prime relation ideal in the coordinate
ring of the selected point.  Neither (1.1)--(1.4) nor the current origin
`A_fin` construction uses that ideal.  Therefore a degree argument built
only from the universal exponential graph, the orbit of `P_N`, and the
selected Hasse prime has not yet consumed the contradiction hypothesis.

This gives the decisive falsification test:

```text
If an alleged degree upper bound still makes sense after deleting the
point x and its relation ideal from its inputs, then it is not the missing
Schanuel step and, at the claimed o(nU) scale, is false.              (1.6)
```

## 2. Universal no-go for a canonical upper bound

Let `C_N` be the nonempty class of Waldschmidt packets satisfying
(1.1)--(1.4), and let `L(P)` be their literal Hardy/finite adelic orbit
line.  The existing theorem gives uniformly

```text
deg_hat L(P)>=nU+d(P)log p(P)-E_N,
E_N=o(nU),       d(P)=2rT(P)-r^2>0.                 (2.1)
```

Therefore there is no rule depending only on the universal exponential
connection, the active parameters and functorial constructions applied to
`P` which proves

```text
deg_hat L(P)<=o(nU)       for every P in C_N.        (2.2)
```

This is not a limitation of a particular estimate.  Equations (2.1) and
(2.2) are numerically incompatible on an explicitly nonempty class.

A rule that is defined only when (1.5) holds avoids the unconditional
contradiction, but its proof must use (1.5) through an actual map.  The bare
implication

```text
(trdeg<l) => (deg_hat L(P)<=o(nU))                  (2.3)
```

combined with (2.1) is simply a reformulation of “there is no Schanuel
counterexample.”  Naming (2.3) a geometric degree theorem does not reduce
its logical strength.

## 3. What the exponential D-module actually provides

The ambient exponential-polynomial space has basis

```text
z^a e^(jz),       0<=a<=A, 0<=j<=B.                (3.1)
```

It is the solution space of the constant-coefficient operator

```text
product_(j=0)^B (partial_z-j)^(A+1),                (3.2)
```

or equivalently a direct sum of algebraic meromorphic connections on
`P^1_Q` with exponential factors `e^(jz)` and an irregular singularity at
infinity.  Thus exponential/irregular `D`-module theory is genuinely the
correct category for the ambient analytic functions.

Sabbah's irregular Hodge theory gives canonical irregular Hodge
filtrations for exponential twists and stability under standard functors;
see https://arxiv.org/abs/1511.00176.  Sabbah--Yu prove strictness results
for projective pushforward of exponentially twisted mixed Hodge modules;
see https://arxiv.org/abs/1406.1339.  Twisted de Rham cohomology and its
filtration are developed in https://arxiv.org/abs/1203.2338.

These theorems do not give (0.3), for three separate reasons.

1. An irregular Hodge filtration is an algebraic filtration.  It is not a
   positive Hermitian metric and contains no fixed-circle `L^2` norm.
2. The span of the first `n` Krylov vectors in (1.3) is generally not a
   `D`-submodule: `D^(n-1)P` maps to `D^nP` outside it.  The functorial
   irregular object is the full ambient module or full cyclic module, not
   the literal truncated determinant plane used by `A_fin`.
3. The filtration and Stokes data are attached to the connection and are
   unchanged when the Hardy circle radius varies.  The Hardy metric is not:
   already

```text
||e^(bz)||_(H2(R))^2=I_0(2bR).                      (3.3)
```

   Hence equality with the literal Hardy metric requires an additional
   radius-dependent comparison/anomaly factor.

Rapid-decay homology supplies a perfect period pairing with algebraic de
Rham cohomology for irregular connections; see Hien's construction
https://arxiv.org/abs/math/0505474 and the modern comparison
https://arxiv.org/abs/2206.06095.  Those periods are integrals along
rapid-decay chains reaching the irregular boundary.  Formula (3.3) is a
boundary quadratic norm with complex conjugation on a finite circle.  No
identified theorem equates the two, and any comparison determinant is
exactly an additional Archimedean owner that must be bounded.

Determinants of irregular de Rham comparison can factor into local epsilon
factors; rank-one examples are explicit in
https://arxiv.org/abs/1010.2272.  This is a genuine determinant formula,
but it compares de Rham and moderate-growth realizations.  It neither gives
the Hardy Gram nor specializes at `p` to the truncated-log/Hasse matrix
`A_fin`.

## 4. The finite realization mismatch

The matrix `A_fin` is obtained from:

```text
* a precision-L truncated logarithm;
* clean/deep coefficient splitting;
* Hasse translation at an adaptively selected large integer prime p;
* multiplication by X^T and X^(T-r);
* factorial clearing and literal repeated-T2 attachment.             (4.1)
```

This is an integral coefficient-lattice construction.  It is not the
Frobenius on the meromorphic connection (3.2), not a Stokes matrix, and not
the reduction of a rapid-decay period map.  Passing to an isocrystal or an
isogenous lattice would forget precisely the Smith factors in (1.4).

Consequently an irregular-Hodge realization can be used only after a new
based comparison square proves that its integral local map is (4.1) in the
declared bases.  Equality of ranks, characteristic polynomials, Hodge
numbers or determinant lines after tensoring with `Q_p` is insufficient.

## 5. Quillen, Deligne and arithmetic Riemann--Roch

Determinant of cohomology assigns a line to a perfect cohomology complex.
Quillen metrics add an `L^2` cohomology metric and analytic torsion.
Deligne pairings and arithmetic Riemann--Roch transport these lines and
their anomaly terms.  For example, arithmetic Riemann--Roch in higher
degrees is proved in https://arxiv.org/abs/0802.1400, while a flat
nonunitary extension using Cappell--Miller torsion is developed in
https://arxiv.org/abs/1603.05991.

None gives a free upper bound for the literal line:

* The Hardy Gram of the selected orbit is not the Quillen metric of a
  supplied proper arithmetic family.
* On a disk or punctured curve, boundary conditions and analytic torsion
  are additional data.  They are not determined by the irregular Hodge
  filtration.
* If a Hermitian metric is rescaled by `lambda`, its determinant degree
  changes by the corresponding logarithm while the algebraic cohomology
  and finite Smith data remain fixed.  The Quillen anomaly formula records
  this change rather than bounding it.
* Declaring a metric so that the Quillen norm equals the Hardy norm is
  possible as a definition, but then the large value (0.2) reappears in
  the arithmetic intersection or anomaly term.

Arithmetic Riemann--Roch could become a consumer after a
counterexample-dependent proper complex and a literal metric comparison
are constructed.  It cannot produce the relation map in (0.3) from the
universal connection alone.

## 6. Bost slopes are exact but tautological here

Bost's slope method applies to an injective map of Hermitian lattices and
bounds the source slope by the target slope plus the map height.  Bost's
evaluation-map formulation is surveyed in
https://webusers.imj-prg.fr/~marco.maculan/java/2016/files/ICM06Bost.pdf.

Apply it directly to the literal Roy line.  In rank one, normalize the
target basis to norm one.  If the source basis has

```text
||omega||_infinity=H,       ||omega||_p=p^(-d),      (6.1)
```

then the identity map from source to target has local operator norms

```text
||id||_infinity=H^(-1),     ||id||_p=p^d.            (6.2)
```

Its height is

```text
h(id)=log(H^(-1))+d log p=deg_hat(source)-deg_hat(target).  (6.3)
```

The slope inequality is equality.  In higher rank the determinant version
is the exterior primal/dual inequality already proved.  Therefore Bost
slopes do not upper-bound (0.2) unless one first constructs a different
injective evaluation map whose height is `o(nU)`.

Under (1.5), a relation quotient could in principle provide such a map.
But its injectivity is a zero estimate and its height is the missing
small-value-to-arithmetic bridge.  Bost's formal inequality consumes those
inputs; it does not manufacture them.

There is also a base-field obstruction.  Condition (1.5) does not normally
make the coordinate field a number field.  It only lowers its transcendence
degree below `l`, and that degree may remain positive.  Classical Hermitian
vector bundles over the integers of a number field therefore do not yet
contain the selected point.  One may spread the data over a finitely
generated arithmetic base or use an adelic-curve formalism, but then a
single specified complex embedding has zero mass for the standard smooth
Archimedean measure.  The literal Hardy smallness at that embedding does not
automatically enter the global degree.  Giving the embedding a positive
atomic weight while retaining finite height would itself be a new
Liouville/height theorem of the strength required in (0.3).

## 7. Corrected theorem interface

The non-circular replacement for (0.1) is:

```text
CounterexampleRelativeRoyDegreeDrop(N,x,P,p):
  counterexample   x=(y,e^y), Q-linearly independent y, trdeg(x)<l;
  relation_owner   an explicit finite-height prime ideal I_x and selected
                   equations/cycles, not merely the number trdeg(x);
  roy_seed         the unconditional Waldschmidt P and its literal
                   derivative-orbit determinant line L_Roy;
  relation_map     a based map or perfect cone constructed functorially
                   from I_x and acting nontrivially on that same orbit;
  zero_estimate    injectivity/nonvanishing of relation_map without using
                   the desired transcendence conclusion;
  complex_square   the complex realization is exactly the predeclared
                   Hardy column exterior or Wronskian-Hardy metric;
  finite_square    every integral realization is exactly A_fin on the
                   actual repeated-T2 lines, including clearing and Smith
                   factors, not merely isogenous to it;
  anomaly_ledger   rapid-decay/Hardy, Quillen, boundary, saturation and
                   relation heights are each charged once;
  degree_drop      the slope/determinant-of-cohomology calculation yields
                   deg_hat(L_Roy)<=o(nU).                         (7.1)
```

The lower bound (0.2) then contradicts (7.1).  This interface makes the
contradiction hypothesis visible at the first new arrow and prevents an
unconditional false theorem.

There are two honest classifications:

```text
universal exponential/irregular object:
  constructed in principle, but cannot have the claimed degree upper;

counterexample-relative relation object:
  logically sufficient, but relation_map, zero_estimate, literal local
  squares and subcritical height are all presently open.             (7.2)
```

No current exponential `D`-module, irregular Hodge, rapid-decay period,
Quillen/Deligne, arithmetic Riemann--Roch or Bost-slope theorem supplies
the second object with all clauses of (7.1).

## 8. Reproduction

Run

```powershell
python computations/check_t4_canonical_roy_orbit_degree_bound_quantifier_irregular_hodge.py
```

The checker verifies an actual exact-order/two-channel finite packet without
any Schanuel input, the incompatibility of universal upper and existing
lower bounds, rational metric-anomaly behavior, radius dependence of the
Hardy norm with fixed connection data, the rank-one Bost equality, and the
report's quantifier/status contract.
