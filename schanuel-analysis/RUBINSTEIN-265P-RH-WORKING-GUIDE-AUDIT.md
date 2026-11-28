# Rubinstein 265-page RH working guide: status and transfer audit

Date checked: 2026-11-28

Primary sources:

* [Michael Rubinstein, project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
* [The Alpoge--Claude proof of the Riemann hypothesis explained for the Riemann zeta function, v2 working draft](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf)
* [Alpoge's announcement](https://alpo.ge/remark.pdf)

## 1. Identification and logical status

This is the manuscript the user meant.  Rubinstein's project page describes v2,
dated 2026-11-22, as a 265-page working draft.  It is not a second independent
proof of RH.  It is a human-readable reconstruction of the Alpoge--Claude Lean
development, specialized to the Riemann zeta function.

Rubinstein explicitly says:

* the deduction of RH from the main inequality `(M)` and auxiliary estimates is
  written out;
* the auxiliary estimates `B` and `C` are derived from cited results;
* `(M)` itself is not proved in the manuscript;
* the project page says that `(M)` is reduced to thirteen numbered hypotheses;
* the body of the draft refines these into many smaller inputs, several of which
  are quoted from the Lean development, conditional, or still unwritten.

Therefore the correct status is:

```text
RUBINSTEIN_IS_INDEPENDENT_COMPLETE_PROOF: FALSE
RUBINSTEIN_IS_HIGH_VALUE_READING_GUIDE:    TRUE
MAIN_INEQUALITY_M_PROVED_IN_PAPER:          FALSE
LEAN_DEPENDENCY_RECONSTRUCTION_IN_PROGRESS: TRUE
```

## 2. Proof architecture

The argument is an arithmetic version of Chebyshev's `divisibility <= size`
method.

1. A smoothed prime-power error term `G(x)` is introduced.  A one-sided bound
   `G(x) <= x^(1/2+epsilon)` on arbitrarily large long intervals excludes zeros
   to the right of the critical line.
2. Derivatives of CM theta functions supply smooth prime-power divisibility at
   inert primes, avoiding the floor-function loss in factorial valuations.
3. Iterated theta lifts form a chain of about `sqrt(x)` maps.  Iteration acts as
   a multiplicity amplifier.
4. Local divisibility is transported to global integral lattices and compared
   with archimedean size through slope inequalities.
5. Relative trace-formula estimates put the images of many maps in quantitative
   general position.
6. Denominator losses are controlled through Galois cohomology and twisting.
7. The normalized errors have the form `x/m + m` (plus lower-order terms); taking
   `m ~ sqrt(x)` produces the critical exponent `1/2`.  The draft stresses that
   an `m^2` cost would stop at exponent `2/3`.

The genuinely new package identified by Rubinstein is:

```text
iterated theta lifts as multiplicity
  + local valuation gain
  + global lattice-slope comparison to the linear term
  + quantitative general position
  + denominator control.
```

## 3. Reliability map

### Written out or reduced to standard cited inputs

* the smoothed explicit-formula criterion and the long-interval one-sided
  implication to RH;
* the algebra turning `(M)`, `B`, and `C` into the desired bound for `G`;
* the construction of the combinatorial column sets;
* substantial abstract analytic estimates for theta kernels;
* elementary lattice-slope lemmas and parts of the prime-sum decomposition;
* the deduction of the size inequality from named inputs;
* the deduction of the dimension estimate from three trace/rank/pairing inputs.

### Conditional, quoted, or still missing in the manuscript

* integrality of the actual theta kernels in height-two formal-group logarithm
  coordinates (hypothesis `(B)`, especially `(B4)`);
* strong duality for longer Frobenius orbits and the all-frame form of the local
  valuation theorem;
* the precise passage from the local Taylor-coefficient estimate to the global
  chain of lattices;
* the glued-lattice statement and the total bound for eleven loss sums;
* realization of the actual maps as instances of the abstract theta-kernel
  estimates, including Rallis inner-product, local factors, masses, and level
  normalization;
* a covolume bound precise enough to make the Chowla--Selberg period cancel at
  the required linear scale; Rubinstein calls this the largest gap in the size
  section;
* the central quantitative relative trace-formula estimates and the count with
  rate;
* the uniform Galois-cohomology bound, especially the small-prime and automorphic
  congruence cases;
* construction/assembly of the maps and weights into `(M)` itself.

This classification is about the human-readable manuscript.  It does not by
itself audit whether the external Lean theorem has exactly the intended
mathematical statement or whether every quoted declaration has a non-circular
dependency path.

## 4. What transfers to the Schanuel project

### Directly useful methodology

1. **Amplification by a chain, not a single auxiliary object.**  A weak local
   gain can become decisive if it adds over a long chain while the global cost
   grows only linearly in chain length.
2. **Keep the second asymptotic term.**  Leading-order height or determinant
   estimates are not enough when the target exponent comes from balancing two
   losses.  Exact cancellation at the linear term can decide success or failure.
3. **Separate local gain, archimedean size, rank, and denominators.**  Each is a
   contract with an explicit budget.  This is a much better audit discipline
   than one monolithic auxiliary-function estimate.
4. **Prime-by-prime integral gluing.**  Local valuation data should first be
   expressed as lattice-index statements and only then summed globally.
5. **Multiplicity is simulated structurally.**  Iteration and composition can
   replace an unavailable literal high-order zero, provided rank and denominator
   losses remain controlled.

### Not directly transferable

The theta lifts, CM formal groups, inert-prime identities, relative trace formula,
and Galois-cohomology estimates depend on a specific automorphic/arithmetic
realization.  Schanuel's conjecture currently has no known functor sending the
exponential-algebraic data to this package.  Reusing the words without building
that functor would be an invalid analogy.

For the present marked affine kernel gate `mu_mark(A,B,T)`, the draft suggests
how one might supply:

* stronger local divisibility and congruence depth;
* a chain of integral maps whose slopes are controlled;
* rank/general-position estimates preventing collapse.

It does **not** supply the missing marked-coset conclusion.  Mean slope or a
small homogeneous vector does not force a short representative in a prescribed
affine residue class.  The relevant transfer would require control of the last
successive minimum (equivalently, sufficiently strong lower bounds for all
quotient slopes), together with the same-map local lift conditions.

## 5. Concrete next lemma for Schanuel

The most defensible Rubinstein-inspired target is an affine version of the
chain-slope step:

> Let `F = ker(J_T)` be the saturated exact Hermite--Pade kernel and let `K` be
> its observation body.  Construct a chain of integral maps whose local index
> gains add prime by prime.  Prove that the induced metrized kernel has every
> quotient slope above the threshold equivalent to
> `lambda_d(K,F) <= 1/(C d)`.  If the same-map Bockstein obstruction vanishes,
> then every prescribed mod-2 class has a representative in `K/C`.

The final implication is already a geometry-of-numbers lemma.  The new work is
the all-quotient slope estimate.  Rubinstein's manuscript is useful here because
it makes clear that an average slope/determinant bound is too weak and that the
linear error accumulated along the chain must be budgeted explicitly.

For a mod-16 class the analogous sufficient last-minimum threshold is
`lambda_d(K,F) <= 1/(8 C d)`.

## 6. Reading priority

The efficient order is:

1. Parts I.7--I.9: architecture and the `x/m + m` balance;
2. III.5: local valuation mechanism and hypothesis `(B)`;
3. III.6: local-to-global lattice gluing and loss accounting;
4. III.4 and III.7: theta-kernel norms, slopes, and linear-term cancellation;
5. III.8: trace formula as quantitative general position;
6. III.9: denominator/Galois-cohomology control.

The elementary RH reduction is important for verification but is less likely to
create a new Schanuel tool than the six interfaces above.

```text
SCHANUEL_PROVED: FALSE
CURRENT_MARKED_COSET_GATE_CLOSED: FALSE
RUBINSTEIN_METHOD_HAS_TRANSFERABLE_ARCHITECTURE: TRUE
RUBINSTEIN_SUPPLIES_DIRECT_SCHANUEL_THEOREM: FALSE
```
