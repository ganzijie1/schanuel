# Irregular Hodge strictness: what it supplies and what it does not

## 1. The relevant filtered D-module

The block Krylov rows

```text
C,CA,...,CA^(T-1)                                         (1.1)
```

are finite pieces of the Spencer/Rees presentation of the direct-image
`D`-module attached to the closed immersion

```text
i:Y -> G_m^m.                                              (1.2)
```

The diagonal anchor follows the rank-one exponential connection along the
flow `u |-> exp(au)`.  After Fourier--Laplace reformulation, this is an
**exponential twist** of a regular holonomic module.  It is therefore an
irregular filtered `D`-module; ordinary mixed-Hodge-module strictness does
not by itself include the anchor comparison.

## 2. Available complex strictness

Sabbah--Yu associate an irregular Hodge filtration to an exponentially
twisted mixed Hodge module and prove strictness under projective
push-forward.  In Rees language, the resulting cohomology has no filtration
parameter torsion.  Applied to a suitable compactification/resolution of
`Y`, this supports the following rational conclusion:

```text
forming the filtered de Rham/Spencer cohomology
commutes with passage to the associated graded over C.     (2.1)
```

Thus the rational nonterminal contraction proposed in notes 250--252 is
consistent with a general strictness theorem rather than being an artifact
of a chosen local frame.  It also explains why an exponential rather than
ordinary Hodge filtration is the natural setting.

## 3. Why this does not prove the arithmetic pivot bound

Strictness in (2.1) is a statement over `C` (and, after descent, at best over
a number field).  Target 4.1 of note 253 asks for substantially more:

1. a primitive lattice at every finite place after only fixed divisors are
   removed;
2. an archimedean norm bound for one selected opposite quotient;
3. endpoint cyclicity of the diagonal anchor; and
4. only `O(log(S+1))` cost for the first survival at order `S`.

A torsion-free Rees module over a field supplies none of these metric and
integral assertions.  Note 248's hyperbolic-lattice example remains a direct
counterexample to inferring a one-sided height bound from rational
strictness and duality.

Christopher Dodd's mixed-characteristic gauge theory gives integral
structures for mixed Hodge modules of geometric origin after `p`-adic
completion.  The theorem located there concerns the regular geometric
module; it does not provide a simultaneous number-field lattice with the
required estimates for the irregular exponential twist.  In particular it
does not identify the anchor's Smith quotient or control all primes with one
fixed denominator.

## 4. The precise possible import

Irregular Hodge strictness can legitimately replace the **rational** part of
the chain-level audit:

```text
no hidden associated-graded cohomology
+ compatibility with duality
+ E_1 degeneration.                                      (4.1)
```

The remaining arithmetic theorem is:

### TARGET 4.1 -- INTEGRAL IRREGULAR STRICTNESS FOR THE ANCHOR

Construct an arithmetic Rees lattice for the exponential twist such that,
after inverting one fixed integer depending on `(Y,a)`, its truncated
Spencer push-forward is strict and its diagonal-anchor quotient is generated
by a transition polynomial of fixed degree in the order parameter `S`.
This would give coefficient height `O(log(S+1))` for one transition rather
than `O(S)` for a path of `S` elementary operations.

This target is essentially an arithmetic refinement of Sabbah--Yu plus the
endpoint/Smith statement in note 253.  No theorem found in the irregular
Hodge literature includes that refinement.

## References

C. Sabbah and J.-D. Yu, *On the irregular Hodge filtration of exponentially
twisted mixed Hodge modules*, arXiv:1406.1339.

C. Dodd, *Differential Operators, Gauges, and Mixed Hodge Modules*,
arXiv:2210.12611.

