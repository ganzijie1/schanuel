# RH Book Part III: theta multiplicity and Schanuel transfer audit

Date: 2026-11-27

## 1. Scope and evidence

This audit reads Part III, Chapters 9--14, of the local readable book at
E:/schanuel/sources/rh-lean-roadmap/docs/book.pdf and checks the corresponding
LaTeX source in docs/src/book/main.tex.  It does not scan the Lean archive in
file order.

The table of contents assigns printed pages 60--100 to Part III.  In the PDF
file these are physical pages 61--101.  The chapter starts were visually
checked at physical pages 67, 74, 82, 90 and 94, and the end of Chapter 14 at
physical page 101.  The mathematical statements were checked against source
lines 3766--6030.  Transfer-critical complete proofs were also checked in the
appendix:

- B3.08 and B3.09, source lines 28912--29018;
- B3.18--B3.21, source lines 29185--29374;
- B3.26, B3.29 and B3.30, source lines 29521--29680;
- B3.36 and B3.38, source lines 29844--29915;
- B3.39 and B3.41--B3.45, source lines 29916--30015.

The result is a methodology audit, not an independent proof of the Riemann
hypothesis and not a proof of Schanuel's conjecture.

## 2. What one theta lift actually does

The mechanism is not merely that theta lifting raises rank.  One admissible
step packages six compatible objects:

1. a source and target integral automorphic lattice, with weight lattices
   transported by actual source and target lattices;
2. a local theta kernel whose phase is additive modulo integral exponential
   units;
3. a highest-weight differential symbol built from products of column
   minors;
4. a finite class expansion with stabilizer denominators;
5. normalized target-neighbour Hecke operators;
6. an exact source/target indicator identity for the same kernel.

The local kernel has the factorization

    Theta = exp(-Phi) U,
    U after logarithmic substitution is integral.

The formal logarithm is

    ell(T) = sum_{b >= 0} p^(-b) T^(p^(2b)).

The point of this logarithm is not notation.  It identifies exactly which
denominators the formal group can introduce.  The Dieudonne--Dwork criterion
turns integrality of an exponential into one Frobenius-difference congruence.
For p at least 5, B3.08 then reduces every admissible biadditive phase, modulo
an integral exponential unit, to the explicit odd-power phase

    G_c = c A(X,Y) - sigma(c) A(Y,X),
    A(X,Y) = sum_{0 <= i <= l} X^(p^(2i)) Y^(p^(2l+1)) / p^(i+l+1).

After adjoining pi with pi^(p^2-1)=p and making the trace-dual substitution,
the kernel becomes

    exp(-pi^(p+1) H_u / p) times an integral unit.

Thus every dangerous denominator is forced into powers p^(-i) H_u^i.  This
is the first reusable normal-form principle: isolate the nonintegral phase
before differentiating, and make the rest an integral unit.

## 3. The differential operator is a determinantal multiplicity extractor

The weight diagram supplies a product P of column minors.  The arithmetic
operator is the finite contraction

    D_P(f) = sum_alpha [Z^alpha]P alpha! [Z^alpha]f
           = (P(partial_Z) f)(0).

The factorial is therefore structural, not inserted as a later estimate.
The Hasse-derivative identity B3.15 moves every selected linear kernel factor
from the series side to the polynomial side.  Alternation of determinants
then imposes hard capacity constraints:

- a repeated direction in one determinant vanishes;
- a repeated target-column label vanishes;
- each available column can be charged at most once;
- exhausting a set of columns forces the derivative to vanish.

This is the exact analogue of high-order vanishing in a Stepanov auxiliary
function.  The multiplicity is distributed across a weight diagram rather
than concentrated at one ordinary derivative.

The important abstraction is therefore:

    structured alternating test
      + coefficient contraction
      + nonvanishing capacity theorem
      = combinatorial multiplicity certificate.

An arbitrary large derivative does not suffice.  The determinant structure
is what prevents formal-group denominator terms from consuming the same
column repeatedly.

## 4. Factorials against formal-group denominators

B3.17 splits the substituted phase into four pieces through the required
degree:

1. pure marked-position monomials;
2. marked monomials times one linear remaining factor;
3. terms of remaining degree at least p;
4. p times an integral series.

For a nonzero differential pairing, B3.18 extracts three factorial families:
the marked top exponents, the total number of linear factors, and the
remaining monomial exponents.  Against them it records three denominator
costs:

- one p^(-1) for each chosen phase factor;
- the logarithmic denominators already absorbed in the explicit phase;
- digit-sum errors in Legendre's formula.

The basic arithmetic inequality is

    v_p(a!) >= a/(p-1) - ell_p(a).

After all three factorial families are combined, B3.20 leaves the main gain

    gamma_p sum_s alpha_s,   gamma_p = p/(p^2-1),

minus explicit consumption and the digit-loss term delta.  B3.21 then gives
one common bound for every nonzero entry.  First-distance charging and column
capacity produce two useful exponents:

    A_v = ordinary gain g_A,
    B_v = enhanced gain g_B.

The selected-column estimate pays a known power of p and recovers B_v.  This
is the second reusable principle:

    factorial supply - enumerated denominator demand - digit loss
    must be proved termwise before summing entries.

It is not valid to count only factorial valuations, or to regard all power
series coefficients as integral.  The explicit phase and the determinant
capacity bounds are both indispensable.

## 5. From one entry to a whole integral lattice

B3.26 passes from entry estimates to every coefficient of the frame jet.
B3.29 adds the exponents from distinct local positions because the phase
difference is absorbed into one integral unit.  B3.30 then converts the
coefficient bound into an inclusion of actual automorphic lattices:

    valuation of normalized output Hecke operator times K_j(f)
      >= sum of local gains - d_G(j).

Here d_G(j) is not an asymptotic error.  It is the p-adic valuation of the
finite stabilizer or terminal class denominator.  The descent from the large
coefficient field to the number field uses a coordinate minor and elimination
of dependent vectors.  Consequently the theorem is uniform for every input
in the source lattice, not merely for a chosen period.

This local-to-lattice step is highly transferable as a proof pattern:

1. prove a bound for every coefficient in every admissible frame;
2. control the finite orbit denominator explicitly;
3. descend the coefficient statement to the declared number field;
4. conclude an inclusion of the whole output lattice.

Any proposed Schanuel transfer that only proves divisibility of a selected
scalar value has not reached the corresponding interface.

## 6. Why Hecke commutation is the enhancement mechanism

The normalized target-neighbour operators are integral on the output lattice.
The same theta kernel is also a linear function of a lattice-containment
indicator.  Counting lower target neighbours and upper source neighbours
gives the Gaussian-binomial convolution B3.36.  After normalization this is
an exact one-step identity, not an inequality.

Iterating it and multiplying by the reciprocal complete-symmetric polynomial
produces B3.38:

    Z_(v,b) K^[b] = p^(P_v(b)) K^[b] y_v.

All coefficients of Z_(v,b) are integral, and its identity coefficient has
the extra valuation E_v needed to cover the unmodified term.  The enhanced
gain is therefore

    B_v(b) - P_v(b),

where P_v is the exact exchange price.  The price is paid once in the
commutation identity.  It is not paid independently for every output
coefficient.

The transferable abstraction is an integral intertwining polynomial:

    output polynomial in integral correspondences
      composed with the lift
    = explicit scalar
      times the lift composed with one input correspondence.

Without an exact identity of this kind, a multilevel lift can accumulate
denominators as quickly as it accumulates factorials.

## 7. Chain induction and the maximum principle

At distinct places the input operators commute.  This permits simultaneous
prefix identities and leads to a layerwise choice:

    max(enhanced gain - exchange price, ordinary gain).

B3.41 proves the prefix bound by moving complementary input operators into
the still-integral source, applying the selected output operators, and
dividing by the exact p-power from the commutation identity.  B3.42 handles
all selection rules at once by enlarging the initial lattice by a finite
enhancement allowance.  Its final budget is

    sum over layers and places of the layerwise maximum
      - sum of stabilizer losses.

The ceiling arithmetic is part of the proof: real-valued gains are converted
to powers of the coefficient uniformizer without losing a layer each time.
B3.43 bounds the total enhancement allowance by

    m gamma_p sum_s alpha_s.

This yields the third reusable principle:

    do not choose ordinary versus enhanced estimates globally;
    choose the better branch at each layer, and prepay only the total
    positive shortfall in the initial lattice.

This is the precise content behind the informal phrase multilevel theta
lifting raises multiplicity.

## 8. What Chapter 14 adds

Chapter 14 does not create a new local multiplicity theorem.  It compiles
global arithmetic Frobenius orbits into the local cyclic position sets and
checks that the actual weight diagrams satisfy the local hypotheses.  It
also supplies explicit upper bounds for the exchange price and defines which
orbits may use the enhanced branch.

The global service theorem depends on:

- a number-field host with prescribed Frobenius classes;
- even local orbit length and inert-class primes;
- a compatible filling of all weight diagrams;
- window and spacing inequalities for ranks, weights and offsets;
- the same embeddings and ties at every permitted local model.

These are synchronization conditions, not cosmetic parameter choices.  They
are the reason the local gains can be summed over a global family.

## 9. Schanuel transfer matrix

### Directly portable proof technology

The following tools do not logically require unitary groups:

- Frobenius-difference normal form for exponential formal series;
- separation of a nonintegral phase from an integral unit;
- determinantal/Hasse differential contraction as a multiplicity test;
- a termwise factorial-versus-denominator ledger;
- capacity bounds obtained from alternation and repeated-label vanishing;
- coefficient-to-whole-lattice descent with an explicit finite denominator;
- exact integral intertwining polynomials;
- prefix induction with a layerwise maximum and one prepaid allowance.

These can guide the existing Common--Roy program.  In particular they sharpen
the desired multilevel-theta tool from an analogy into a required interface.

### Portable only after new Schanuel-specific suppliers

The following items are conditional:

- A formal exponential kernel for arbitrary algebraic logarithm labels must
  admit a Dwork-type phase normal form.  No such kernel is currently built.
- A highest-weight or alternating test must encode the rank defect of a
  putative algebraic relation among exponentials.  The unitary weight diagram
  does not automatically encode transcendence degree.
- There must be integral input and output lattices over one number field and
  a finite class expansion whose denominator is known.
- A Hecke-like input correspondence and integral output correspondences must
  satisfy an exact intertwining identity on that same kernel.
- The resulting divided object must be the same Common--Roy column object
  used by the archimedean metric and height comparison.
- Residual torsion and exceptional primes need one uniform window budget.

### Not presently transferable as a theorem

The following RH suppliers are problem-specific and cannot simply be renamed:

- positive definite unitary dual pairs and local Howe duality;
- the Rallis, seesaw and Siegel--Weil identities;
- lattice-neighbour counts for the particular rank increase t+1;
- the host's inert Frobenius orbits and marked-position weight windows;
- the Green and VWin inputs and the 46-field HypsAlt synchronization witness.

They may inspire analogues, but none currently has a label-preserving map to
arbitrary algebraic exponential data.

## 10. Required new interface

The appropriate next target is a SchanuelThetaMultiplicityProvider, not an
unqualified use of theta lifting.  A valid provider must return:

1. one number field and coefficient DVR for the chosen algebraic exponential
   labels;
2. source and target integral lattices and a chain of actual maps;
3. a local kernel with an explicit nonintegral phase and integral cofactor;
4. an alternating differential symbol whose nonzero contraction detects the
   hypothesized rank defect;
5. a proved local gain, denominator loss and exceptional-prime support;
6. integral input/output correspondences with an exact commutation price;
7. a whole-lattice chain bound after one initial allowance;
8. a map back to the existing Common--Roy endpoint preserving labels,
   pairing, divided lattice and metric;
9. an archimedean upper bound on that same metrized object.

Items 1--7 would instantiate the Part III methodology.  Items 8--9 are still
needed to reach Gate I.  Part III by itself supplies neither.

## 11. Verdict

RH_PART_III_SINGLE_LIFT_METHOD: CLOSED_AS_A_READABLE_DEPENDENCY_CHAIN

RH_PART_III_FACTORIAL_DENOMINATOR_LEDGER: CLOSED

RH_PART_III_HECKE_PREFIX_INDUCTION: CLOSED

SCHANUEL_THETA_KERNEL_PROVIDER: OPEN

SCHANUEL_RANK_DEFECT_DIFFERENTIAL_SYMBOL: OPEN

COMMONROY_SAME_OBJECT_RETURN_MAP: OPEN

COMMONROY_ARCHIMEDEAN_SLOPE_CONTRADICTION: OPEN

GATE_I: OPEN

SCHANUEL_PROVED: FALSE

## Reproduction

Run:

    python computations/check_rh_book_part_iii_theta_multiplicity_schanuel_audit.py

The checker reads only selected source slices and the report.  It does not
load the PDF into memory, invoke symbolic algebra or scan Lean modules.
