# RH book Part VI audit: VWin and a residual-window contract for Schanuel

Date: 2026-11-27

## Scope and status

This audit reads Part VI of the local readable book, Chapters 26--31
(`docs/src/book/main.tex`, printed pp. 196--261), its Chinese reading guide,
and the small set of Lean source declarations named by that guide.  The six
chapters are:

1. the window bound and its inputs;
2. three length bounds;
3. the cyclotomic tower and a common window;
4. summing the plus component by classes;
5. automorphic counts and deformation rigidity;
6. the exponent 401 and the downstream window.

This is a methodology and interface audit.  It is not an independent
verification of RH, VWin, or the thousands of cited subsidiary results.  It
does not prove Schanuel's conjecture.

## 1. VWin is a total weighted length statement

For a number field E, prime ell, and twist k, Part VI uses the localization
kernel

    Sha_{ell,k}(E) = ker(H^1(G_{E,S_ell}, Q_ell/Z_ell(-k))
                         -> product_{v|ell} H^1(G_{E_v}, Q_ell/Z_ell(-k))).

The asserted output is not pointwise vanishing.  Uniformly on a selected
interval [Y,Y^2], it bounds

    sum_{ell in S} log(ell) sum_{1 <= k < floor(x^401)} length Sha_{ell,k}(E)
      <= exp(x^epsilon/2)

for every finite prime set S and every associated field E.  The Lean
declarations `UpperTheory.Top.VVle`, `VWinAt`, and `VWin` preserve these
quantifiers.  Therefore a Schanuel transfer may consume a weighted aggregate
budget, but may not silently replace it by vanishing of every torsion class.

## 2. The three budgets have different owners

Theorem B6.08 splits the odd-prime length into the two complex-conjugation
eigenspaces and adds three independently owned contributions:

    dyadic budget B_2 * log 2 + negative budget B_- + positive budget B_+.

The local source agrees: `length_eq_add_eigen` uses the idempotents
(1 +/- sign*c)/2 when 2 is a unit, and `ShaPlus` and `ShaMinus` use the
(-1)^k and (-1)^(k+1) eigenspaces.  This splitting is unavailable at ell=2,
so the dyadic term must remain separate.

The negative part is controlled by Bernoulli integrality, nonvanishing and
Poitou--Tate/Jacobi-sum descent.  Its uniform budget is explicit and is then
absorbed into the final exponential allowance.  The positive part is not a
mirror image: it is decomposed into character classes I, II, III, IV, V, Vs,
and Z; automorphic/deformation counts handle most classes, class IV is sent
to a fixed cyclotomic layer, and class Z is proved to vanish.  The dyadic
part comes from the common Iwasawa-window construction plus a quadratic
comparison.  These three mechanisms cannot be merged before their separate
finiteness and loss statements are established.

## 3. The common window is a finite-centre theorem

In a cyclotomic tower the Sha length is rewritten as the length of a twisted
cokernel

    X / ((u^k tau)^(ell^m) - 1) X.

If X has at most R generators, Smith reduction produces at most R centres
s_i in Z_ell.  Away from small ell-adic balls around those centres, all
twisted cokernel lengths have a uniform logarithmic bound.  Below a cutoff Z,
each centre excludes at most one integer k, because the forbidden congruence
class has modulus greater than Z.  Hence there are at most R exceptional
twists, not an unstructured exceptional set.

Lemma B6.24 is the combinatorial selector.  For any set of at most R
exceptions it chooses one interval [Y,Y^2], with

    X^(1/J) <= Y,  Y^2 <= X,
    J = 2^(R+2) (C_t/eta)^R,

such that every exception still below x^C_t throughout the interval is
already below x^eta.  Theorem B6.27 applies this once to the union of the
dyadic exceptions and the finitely many fixed odd-prime tower exceptions.
This is the exact meaning of a common window: one interval works for all
listed suppliers, because their exceptional loci have a common finite-rank
description.

## 4. Positive classes are compressed by automorphic rigidity

The positive budget converts Selmer length into cotangent length in a graded
deformation ring.  The grading has negative, zero, and positive weights.
Two-sided characteristic-zero points are classified into irreducible and
block cases; diagonal torus conjugation identifies points in the same orbit.
Adjoint/Bloch--Kato vanishing and ordinary Taylor--Wiles derivation counts
force tangent dimension at two-sided points to be at most one.

The algebraic comparison then uses Smith reduction in weight -1 and a Rees/
Koszul intersection calculation.  A finite set of two-sided orbit
representatives controls the cotangent length by valuations of a single
weight-zero trace-difference function:

    length C_{-1}(F) <= 2 sum_{xi in T} v(xi(a)).

Automorphic trace bounds package those valuations into one nonzero rational
integer chosen before ell.  Consequently summing over ell is charged once by
the archimedean size of that integer.  The useful pattern is thus

    residual class -> deformation tangent -> finite rigid orbits
      -> one global arithmetic integer -> summed local valuation budget.

Rigidity is essential.  Finite generation alone only bounds the number of
ell-adic centres; it does not make the trace-difference product nonzero and
does not control two-sided deformation families.

## 5. What the exponent 401 means

Chapter 31 computes a downstream rank cutoff.  With page exponent e_P=12,

    c_TO = 28 e_P + 41 = 377,
    C_t = c_TO + 24 = 401.

The internal rank calculation gives t <= x^400.  A later scale change needs
x^400 <= (x')^401, so VWin is requested up to exponent 401.  Thus 401 is a
pipeline coverage margin, not a critical exponent of Sha, cyclotomic torsion,
or transcendence.  It must not be copied into a Schanuel argument unless an
independent Schanuel consumer produces the same rank/cutoff calculation.

## 6. Schanuel residual torsion/window analogue

The transferable object is not VWin itself.  It is the following proposed
contract, named `SchanuelResidualWindow`.

### Supplier data

For every finite exponential relation packet P and scale x, supply:

1. an integral residual module X(P) with a proof that at most R(P) generators
   control every local torsion/cokernel obstruction used by the packet;
2. a single tower or deformation operator tau and twist parameter k such
   that each obstruction length is literally a twisted-cokernel length, or a
   proved inequality to one with an explicit loss;
3. a sign/involution decomposition at odd primes and a separately owned
   dyadic budget;
4. centres s_{ell,i} whose balls contain every large local obstruction, with
   at most one integer twist per centre below each cutoff;
5. a finite list of residual character/deformation classes covering every
   obstruction exactly once;
6. for every two-sided class, a rigidity theorem reducing its tangent space
   to dimension at most one and a nonzero global trace/period/resultant
   integer whose local valuations dominate the class length;
7. a height theorem paying the product of those integers once, uniformly in
   ell and in all characters belonging to P.

### Selector and consumer obligations

The selector must form the union of all exceptional centres before choosing
one interval.  It returns [Y,Y^2] and proves every surviving exceptional
twist is below a smaller cutoff x^eta throughout that same interval.  The
Schanuel consumer must then prove:

    residual torsion budget + positive rigid-orbit budget
      + negative/dual budget + dyadic budget
      < the independent archimedean smallness margin

for one and the same auxiliary function, lattice, and relation packet.

The contract must also expose the cutoff exponent as a parameter C_rel
derived from the size of that packet.  There is currently no proof that the
Common--Roy torsion or denominator defects admit the required common tower
operator, finite centre set, involution splitting, or rigid automorphic
realization.  In particular, the existing finite group-ring character line
does not supply `SchanuelResidualWindow`.

## 7. Gate assessment

    VWIN TOTAL-LENGTH QUANTIFIERS UNDERSTOOD                 CLOSED
    THREE-BUDGET OWNERSHIP (2, MINUS, PLUS)                  CLOSED
    FINITE-CENTRE COMMON-WINDOW MECHANISM                    CLOSED
    AUTOMORPHIC RIGID-ORBIT / VALUATION PATTERN              CLOSED
    EXPONENT 401 INTERPRETATION                              CLOSED
    COMMON--ROY TWISTED-COKERNEL OWNER                       OPEN
    COMMON--ROY SIGN-SPLIT RESIDUAL MODULE                   OPEN
    SCHANUEL TWO-SIDED RIGIDITY AND GLOBAL INTEGER           OPEN
    SCHANUEL SAME-OBJECT ARCHIMEDEAN DOMINATION               OPEN

Therefore Part VI supplies a precise new design pattern and a falsifiable
interface, but it does not close Gate I and does not authorize entry into a
claim of Schanuel's conjecture.

## Source anchors

- `sources/rh-lean-roadmap/docs/src/book/main.tex`, lines 11764--14665.
- `sources/rh-lean-roadmap/docs/src/reading-guide-zh.tex`, VWin discussion
  and declaration map near lines 262--309.
- `anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/
  CharacterBoxes/ExistsPageN.lean`.
- `anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/
  AutomorphicVarieties/LengthEqAddEigen.lean`.
- `anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/
  AutomorphicVarieties/ModularityArgument/ThresholdArguments/
  DenseThresholdCases/RigSp4.lean`.
- `anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/
  CharacterBoxes/EventuallyRankLeRpowOfLtOneDivFiftytwo.lean`.

