# 981. A flag exceptional subvariety does not yet give an Ax germ

## Status

`AUDIT / EXACT MISSING IMPLICATION`.  Note 980 correctly replaces the
varying-form packet by a flag-variety exceptional-set problem.  Its final
Ax--Schanuel sentence requires two further inputs which are not consequences
of the Evertse--Ferretti theorem:

1. the pullback of the flag exceptional set must contain a nonconstant germ
   satisfying the exponential differential equations, not merely an
   algebraic germ in the circuit variety; and
2. that exponential germ must be atypical in the Ax dimension sense, or the
   flag map must be realized as an actual period map with the corresponding
   maximal-algebraic-germ theorem.

A proper algebraic condition in an auxiliary flag variety alone implies
neither statement.

## 1. The exact classical Ax input

Put

```text
G_n=Ga^n x Gm^n,
Gamma_exp={(x,exp x)}.
```

Let `tau:X dashrightarrow F` be an algebraic flag map and let `E subset F`
be a proper algebraic subvariety.  On the domain of `tau`, put

```text
Z_E=an irreducible component of closure(X intersect tau^(-1)(E)). (1.1)
```

The following is a direct, rigorous consequence of exponential
Ax--Schanuel.

### Proposition 1.1 -- FLAG-TO-AX DIMENSION CRITERION

Assume there is a positive-dimensional analytically irreducible component

```text
A subset Z_E intersect Gamma_exp                         (1.2)
```

such that

```text
dim Z_E < dim A+n.                                      (1.3)
```

Then there is a nonzero `m in Z^n` and a constant `b in C` such that on
`A`

```text
m dot x=b,              y^m=exp(b).                      (1.4)
```

Thus `A` is contained in a proper exponential weakly special coset.

### Proof

If the additive projection of `A` were not contained in a translate of a
proper rational linear subspace, Ax--Schanuel would give

```text
dim Z_E >= dim A+n,
```

contrary to (1.3).  Hence `m dot x=b` for some nonzero integer `m`.  On the
exponential graph this gives `y^m=exp(m dot x)=exp(b)`. QED.

Proposition 1.1 is the smallest ordinary Ax statement that would justify
the last paragraph of Note 980.  The word `proper` for `E` does not imply
(1.3): its pullback may have exactly the expected dimension.  More
importantly, it does not imply the existence of (1.2).

## 2. The isolated-circuit obstruction

For a minimal Schanuel counterexample, Notes 1 and 621 give

```text
germ_p(W intersect Gamma_exp)={p}.                       (2.1)
```

At a simple transverse point this is already visible from

```text
T_pW intersect T_pGamma_exp=0.                           (2.2)
```

The flag in Notes 976--980 is built from coefficient spaces, Newton tails,
and quotient-Pade comparison maps.  Pulling a flag equation back to `W`
therefore produces equations on an algebraic germ of `W`.  A curve in that
germ generally satisfies neither

```text
dy_i=y_i dx_i                                             (2.3)
```

nor `y_i=exp(x_i)`.  By (2.1), no nonconstant germ through `p` can satisfy
both the circuit equations and the exponential equations.  Consequently a
flag exceptional subvariety cannot be inserted into Proposition 1.1 without
a new deformation or period realization.

This is a typing obstruction, not a missing estimate: Ax--Schanuel applies
to differential/exponential solutions, whereas the Evertse--Ferretti
exceptional set contains algebraic flag points.

## 3. Proper flag incidence does not force an integer character

Even if one ignores (2.1), a proper flag condition need not be rational in
the sense required by exponential weak specialness.  A point or linear
subvariety of a flag variety defined over `Qbar` can encode a line generated
by

```text
(1,sqrt(2),sqrt(3)),                                     (3.1)
```

which contains no nonzero rational vector.  Its pullback gives an algebraic
linear differential relation with algebraic coefficients, not an integer
character.

Note 550 supplies a geometric version of exactly this failure.  It constructs
a smooth, additively and multiplicatively free, properly rotund variety whose
mixed cofactor flag has proper one-dimensional image.  Its generic flag
fibres have a constant irrational algebraic direction and are not
exponential weakly special.  Note 557 shows that functional Ax only improves
this to a character-or-vertical dichotomy; rationalization of the remaining
direction stays open.

Hence the implication

```text
tau(W) lies in a proper algebraic E subset F
  => W has an integer additive-multiplicative character             (3.2)
```

is false for general free properly rotund varieties.

## 4. What Evertse--Ferretti supplies

The projective-variety Subspace Theorem supplies finitely many proper
algebraic exceptional subvarieties containing the sufficiently small
number-field points.  It does not assert that these subvarieties are
Schubert varieties, group orbits, monodromy loci, or weakly special loci.
Their defining equations arise from the chosen sections and height
inequality.  Therefore the theorem can provide the `E` of (1.1), but neither
(1.2), (1.3), nor an integer character.

The full-spanning packet of Note 979 shows that no single proper *linear*
subspace contains all coordinate Plucker vectors.  It does not classify the
proper nonlinear subvarieties supplied by the projective-variety theorem,
and it does not make their inverse images Ax-atypical.

## 5. The period-map theorem that looks closest

There is a genuine theorem of the desired shape for period maps.  For a
variation of Hodge structure with local lifted period map

```text
psi:B -> Dcheck,
```

and an algebraic `Etilde subset Dcheck`, a germ of an irreducible algebraic
subvariety which is **maximal** among algebraic germs mapped into `Etilde` is
weakly special.  This is a consequence of the Ax--Schanuel theorem for
variations of Hodge structure and algebraic-monodromy orbit closure.

It does not directly apply to Note 980.  To use it one must prove all of:

1. the Katz--Pade/Newton flag map is the local lift of a polarizable
   variation of Hodge structure, or of a mixed variation covered by the
   corresponding mixed Ax--Schanuel theorem;
2. the flag exceptional variety is the pullback of an algebraic subvariety
   of the compact dual of that period domain;
3. the selected circuit germ is maximal among algebraic germs mapped into
   that subvariety; and
4. Hodge weak specialness for this realization yields a fixed nonzero
   integer exponential character in the original `(x,y)` coordinates.

None of items 1--4 is established in Notes 976--980.  An abstract flag
variety and a line bundle on it are not by themselves a period domain or a
variation of Hodge structure.

Jet versions of Ax--Schanuel do not remove this requirement.  They control
jets of an already existing nonconstant uniformizing or period-map germ.
They do not manufacture such a germ from the isolated point (2.1).

## 6. Two exact sufficient bridges

The final step of Note 980 would be valid after proving either one of the
following statements.

### Bridge A -- EXPONENTIAL ATYPICAL-LIFT

For every exceptional component `E` which contains the selected flag point,
construct `Z_E` and a positive-dimensional `A` through the selected point
satisfying (1.2)--(1.3).

Classical exponential Ax--Schanuel then gives (1.4).  In the minimal-circuit
setting, the mere existence of the positive-dimensional `A subset
W intersect Gamma_exp` already contradicts (2.1).

### Bridge B -- PERIOD-FLAG REALIZATION

Construct the period realization in items 1--4 of Section 5 and prove the
maximal-algebraic-germ condition.  The Hodge-theoretic maximal-germ theorem
then gives weak specialness, after which item 4 transports it to the
exponential character lattice.

Bridge A is incompatible with the current isolated germ unless a genuinely
new arithmetic deformation is added.  Bridge B is precisely an arithmetic
period realization, not a consequence of the present Pade flag geometry.

## 7. Radial saturation does not bypass the gap

If one tries the alternative in Note 980, a proper exceptional inverse image
`B subset W` need not contain the selected generic point.  If it is defined
over `Qbar` and does contain that generic point, then it contains all of `W`,
so it is not a proper subvariety of `W`.  Moreover, flowing an analytic or
algebraic support of dimension `d` by a transcendental radial flow does not
by parameter count prove that its **Zariski closure** has dimension at most
`d+1`.

Notes 157--159 only give the following conditional implication:

```text
if an algebraic R-stable Z contains p and dim Z<=n,
then Ax--Schanuel gives a contradiction.                  (7.1)
```

The flag exceptional set supplies neither `R`-stability, containment of
`p`, nor the algebraic dimension bound in (7.1).

## Verdict

`PROVED SUFFICIENT CONDITION`: (1.2)--(1.3) imply an exponential weakly
special coset by ordinary Ax--Schanuel.

`DIRECT COUNTEREVIDENCE`: a proper algebraic flag/cofactor image need not
carry a rational character; Note 550 gives a properly rotund example.

`NOT COVERED BY EXISTING THEOREMS`: Evertse--Ferretti classifies no
exceptional component as weakly special; ordinary and jet Ax--Schanuel need
a nonconstant exponential germ; period-map maximal-germ theorems require a
VHS/VMHS realization and maximality which are absent here.

`MINIMAL MISSING INPUT`: either EXPONENTIAL ATYPICAL-LIFT or PERIOD-FLAG
REALIZATION, including transport from Hodge weak specialness to an integer
exponential character.
