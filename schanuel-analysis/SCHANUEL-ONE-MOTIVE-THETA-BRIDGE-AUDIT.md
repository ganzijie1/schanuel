# Schanuel one-motive to multilevel-theta bridge audit

Date: 2026-11-26

## 1. Result of the audit

The toric one-motive formulation gives an exact target for a Schanuel proof,
but it does not yet provide the arithmetic input consumed by the shortened RH
theta chain.  The currently valid implication diagram is

```text
Schanuel tuple t
  -> toric one-motive M_t=[Z -> G_m^s]
  -> Grothendieck--Andre period inequality for M_t
  <=> Schanuel inequality for t, after the standard rank reduction.
```

The final arrow is an equivalence/reformulation, not a theorem available as an
input.  The proposed theta route must therefore prove the relevant period
inequality without importing the generalized period conjecture.

The new precise obstruction isolated here is a **point-to-model mismatch**.
The field `Q(exp(t_1),...,exp(t_s))` is finitely generated, so it does have
divisorial valuations after choosing a model.  What is missing is a theorem
which turns analytic smallness at the specified complex comparison point
`t=(t_i)` into a strict global divisor/height inequality on that model.  A
product formula by itself cannot make that conversion.

## 2. Correct one-motive and target

Let `t_1,...,t_s` be Q-linearly independent complex numbers and put
`a_i=exp(t_i)`.  The standard toric one-motive is

```text
M_t = [u: Z -> G_m^s],       u(1)=(a_1,...,a_s).          (2.1)
```

This corrects the occasionally used but different object
`[Z^s -> G_m^s], e_i |-> a_i`.  Bertolin explicitly identifies Schanuel with
the Grothendieck--Andre period conjecture for (2.1).  If an integral relation
among the `t_i` is congruent to a multiple of `2*pi*i`, the usual rank
reduction includes the Tate period and quotients the corresponding lattice;
one may not silently infer multiplicative independence of the `a_i` merely
from Q-linear independence of the `t_i`.

The period matrix contains the logarithmic comparison data `t_i` and the Tate
period `2*pi*i`, while the field of definition contains the `a_i`.  Its
predicted motivic dimension yields the desired lower bound

```text
trdeg_Q Q(t_1,...,t_s,a_1,...,a_s) >= s.                 (2.2)
```

Thus a proof of the required period inequality proves Schanuel, but citing
that inequality assumes a statement of exactly the required strength.

## 3. What existing one-motive theorems do and do not supply

Huber--Wuestholz determine all Qbar-linear relations among 1-periods and prove
the corresponding Kontsevich period statement.  This is a depth-one or linear
result.  It does not prove the algebraic-independence inequality (2.2).

The distinction is logically unavoidable.  If `x` is transcendental, then
`x,x^2` are Qbar-linearly independent but generate a field of transcendence
degree one.  A pair of algebraically independent numbers has the same linear
relation space but transcendence degree two.  Therefore no theorem whose
entire output is the linear-relation space can distinguish the two cases.

Bertolin's 2026 motivic-Galois dimension formula identifies the correct
right-hand side in terms of multiplicative rank.  It computes the dimension
which the period conjecture predicts; it does not establish that the chosen
period point has that transcendence degree.  Dimension of a period torsor and
genericity of a specified comparison point are separate assertions.

Ax's differential Schanuel theorem likewise proves the functional/differential
analogue.  Specializing a functional generic point to arbitrary complex
constants can lower transcendence degree, so a specialization theorem with
height control is still required.

## 4. Why the RH theta chain cannot yet be applied

The shortened RH proof fixes a CM number field and uses:

```text
finite primes and integral lattices
  + inert-prime theta-derivative divisibility
  + a nonzero injective theta chain
  + seesaw/Rallis norm identities
  + one common Gram determinant
  + the number-field product formula.
```

For (2.1), the natural field of definition

```text
K_t = Q(a_1,...,a_s)                                      (4.1)
```

need not be a number field.  It is finitely generated, so after choosing a
normal projective arithmetic model it has codimension-one valuations and a
product formula.  This observation removes the overly strong claim that the
toric object has no finite-place arithmetic.

However, the fixed embedding `K_t -> C` and the selected logarithms `t_i` are
pointwise comparison data.  Divisorial heights on a model measure orders along
codimension-one subvarieties (and, in an arithmetic model, integrated
archimedean contributions).  They do not automatically record exceptional
smallness at one prescribed complex point.  Consequently

```text
small analytic determinant at t
  -/-> negative global height of the same determinant                 (4.2)
```

without a new point-to-model transfer theorem.  Treating the chosen complex
embedding as if it were one ordinary archimedean place of a number field is
invalid when `trdeg_Q K_t > 0`.

This is the exact place at which the RH covolume comparison stops: its local
twists can vary by prime only after all of them factor one algebraic, nonzero,
globally height-controlled Gram object.  No such object has yet been attached
to the arbitrary Schanuel comparison point.

## 5. Theta degeneration is a route, not yet a bridge

An elliptic theta function degenerates toward toric/Fourier data at a
semi-abelian or Tate boundary.  This makes degeneration a plausible way to
connect the RH theta mechanism to (2.1).  But the following properties must be
uniform through the degeneration:

1. the jet-divisibility increment at every selected finite divisor;
2. injectivity/nonvanishing of every stage on the actual relation line;
3. the seesaw or return identity on one labelled object;
4. integral comparison maps and their denominator heights;
5. archimedean norm bounds after removing powers of the degeneration
   parameter;
6. strict positivity of net gain after boundary and specialization losses.

Analytic convergence of theta functions, or existence of a semi-abelian
limit, proves none of these six uniform statements.  Vanishing powers of the
degeneration parameter can absorb precisely the multiplicity gain one hoped
to retain.

There is also an earlier type obstruction, now isolated in
`SCHANUEL-OM4-DEGENERATING-THETA-CHAIN-AUDIT.md`.  For `s>1`, the literal
one-motive (2.1) has lattice rank one while the character lattice of
`G_m^s` has rank `s`.  A pointwise polarization of the relevant log
one-motive type requires a finite-cokernel injection between these lattices,
so the literal object cannot directly be fed into the polarized
semi-abelian-theta machinery.  A rank-`s` polarized envelope can be built
after adding generators, a degeneration parameter and a positive monodromy
form, but this changes the object and incurs comparison costs.

Even for that envelope, a Riemann/Mumford theta section is not an
automorphic theta lift.  The latter additionally requires a reductive dual
pair, Weil representation, Schwartz datum, labelled stage maps and the
Rallis/seesaw identities.  No audited theorem constructs these data from the
envelope.  Thus `OM-4` fails first at polarization for the literal object and
then, after repair, at the Riemann-theta to automorphic-theta interface.

## 6. Typed bridge contract

A valid `OneMotiveThetaBridge(t,N,m)` must provide all of the following.

```text
OM-1 Exact period target:
  identify the literal period coordinate ring of M_t and prove that the
  terminal determinant inequality implies (2.2), without using the
  Grothendieck--Andre conjecture.

OM-2 Arithmetic spread:
  construct a normal finite-type arithmetic model for K_t, an integral
  lattice, and one nonzero global determinant Delta_N whose special value is
  the analytic Common--Roy endpoint.

OM-3 Point-to-model transfer:
  convert smallness at the prescribed complex comparison point into a
  certified global height/divisor upper bound for Delta_N, with every
  exceptional divisor and specialization loss explicit.

OM-4 Degenerating theta chain:
  construct m labelled theta stages extending over a semi-abelian boundary;
  prove stagewise nonvanishing and a finite-divisor jet gain on Delta_N.

OM-5 Return and local-to-global comparison:
  return every stage to the same Delta_N by exact identities, permit
  place-dependent twists only through one common Gram owner, and bound all
  volume ratios and denominators.

OM-6 Strict net inequality:
  on one normalization prove
  total jet gain - boundary loss - height cost - denominator cost -> +infinity.
```

`OM-3` is the newly isolated central gate.  `OM-4` also consumes the existing
actual-orbit nonvanishing gate; theta amplification cannot create a nonzero
seed from a zero endpoint.

## 7. Falsification tests

Any proposed bridge is rejected if one of these checks fails.

```text
F1  It replaces (2.1) by a non-equivalent one-motive without proving a
    comparison of period fields and motivic dimensions.
F2  It cites the generalized period conjecture or genericity of the period
    point as an input.
F3  It uses a theorem about Qbar-linear relations to conclude algebraic
    independence.
F4  It treats a transcendental complex embedding as a number-field place.
F5  It invokes a product formula without a single nonzero global algebraic
    determinant shared by all local estimates.
F6  It takes a theta limit without uniform control of vanishing orders,
    denominators, norms and stagewise nonvanishing.
F7  It counts theta levels but does not prove a positive net gain on the
    terminal consumer normalization.
```

## 8. Consequence for the research program

The most direct next theorem is no longer the vague statement that theta
lifting should amplify Schanuel multiplicity.  It is:

```text
PointToModelThetaSpecialization

For the actual Common--Roy determinant attached to M_t, construct OM-2 and
OM-3, then show that the semi-abelian theta chain preserves this same global
determinant with the uniform estimates OM-4--OM-6.
```

Until that theorem is proved, the one-motive formulation gives the exact
destination and the RH proof gives a mature amplifier architecture, but no
valid derivation of Schanuel has been obtained.

## 9. Primary sources

- C. Bertolin, *A conjecture in Schanuel style for 1-motives*,
  <https://arxiv.org/abs/2509.08700>.
- C. Bertolin, *Dimension of the motivic Galois group of a 1-motive*,
  <https://arxiv.org/abs/2604.24128>.
- A. Huber and G. Wuestholz, *Transcendence and linear relations of
  1-periods*, <https://arxiv.org/abs/1805.10104>.
- J. Ax, *On Schanuel's conjectures*,
  <https://annals.math.princeton.edu/1971/93-2/p03>.
- R. Wilms, *Degeneration of Riemann theta functions and of the
  Zhang--Kawazumi invariant*, <https://arxiv.org/abs/2101.04024>.
