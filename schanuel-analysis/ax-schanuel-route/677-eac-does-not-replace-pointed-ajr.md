# EAC is not a substitute for pointed AJR

## Logical separation

The exponential-algebraic closedness (EAC/SEAC) principle concerns existence
of generic points of the exponential graph on suitably free and rotund
varieties.  Pointed AJR has a different shape: it requires prescribed
derivatives of the *fixed* relation ideal `I(W)` to vanish at the already
selected point `p`.

Thus EAC does not imply the condition

    (delta^alpha f_j)(p)=0

for the generators of an arbitrary minimal counterexample.  EAC can produce a
new generic solution on another fibre, while AJR must control the given
transcendental fibre and its branch-labelled Tate coordinates.

## Literature check

The model-theoretic characterization of the complex exponential field treats
the Schanuel property and strong exponential-algebraic closedness as separate
axioms.  In particular, replacing the arithmetic input by EAC alone would be
a circular strengthening, not a consequence of Ax--Schanuel.

Relevant references:

- Zilber, *Exponential sums equations and the Schanuel conjecture*;
- Kirby, *Pseudo-exponential maps, variants, and quasiminimality*;
- Aslanyan--Kirby--Mantova, *A geometric approach to some systems of
  exponential equations*.

## Consequence for this project

The finite pointed-AJR closure theorem (Note 676) remains the correct target.
An exceptional-intersection theorem may help construct the comparison family,
but it must still supply all of the following at the selected branch:

1. the actual generators of `I(W)`;
2. Tate derivatives through the stabilization depth `q_0`;
3. a faithful comparison identifying those derivatives with the algebraic
   `delta`-jets.

Without these three data, EAC or a generic Ax--Schanuel intersection result
does not close the Schanuel argument.

## Status

`PROVED LOGICAL DISTINCTION`: EAC/SEAC and pointed AJR have different
quantifiers and neither can be silently substituted for the other.

`OPEN`: construct pointed AJR by arithmetic-period or interpolation methods.
