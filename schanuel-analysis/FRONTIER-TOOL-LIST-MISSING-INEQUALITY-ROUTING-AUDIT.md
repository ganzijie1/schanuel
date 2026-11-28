# Frontier-tool routing for the two missing Schanuel inequalities

Date: 2026-11-28

## 0. Verdict

The supplied arithmetic-algebraic-geometry tool list is useful only after it
is routed to the two literal gates.  Names of theories are not suppliers.

```text
ARCHIMEDEAN_DIRECTIONAL_ESCAPE_GATE:                 OPEN
FINITE_PLACE_SECOND_FAN_GATE:                        OPEN
ARAKElOV_SLOPES_SUPPLY_DIRECTIONAL_ESCAPE_AS_STATED: FALSE
INHOMOGENEOUS_SIEGEL_OUTSIDE_SUBSPACE_IS_SUBCRITICAL: FALSE
PRISMATIC_OR_NYGAARD_STRUCTURE_ON_LITERAL_JETS:      NOT_CONSTRUCTED
CONDENSED_EXACTNESS_SUPPLIES_METRIC_HEIGHT:           FALSE
AX_SCHANUEL_IMPLIES_NUMBER_SCHANUEL:                  FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact routing criterion

A result is directly useful only if it proves at least one of:

```text
rho_obs<=exp(o(N));
multi-Spencer Toeplitz rank=m(B+1)-T with exp(o(N)) normalized height;
delta_2 log D=o(N) by an integral second Bockstein fan.
```

Average covolume, categorical exactness, rational rank without Smith control,
or functional transcendence without an arithmetic specialization theorem do
not meet this criterion.

## 2. Arakelov geometry, Bost slopes, and adelic bundles

Hermitian vector bundles, adelic line bundles, arithmetic intersection, and
Bost/Harder--Narasimhan slopes are the closest items in the supplied list.
They correctly package the contact lattice height and its successive minima.
However, the exact shell threshold is directional:

```text
rho_obs=max_(ell!=0) min_(s,v:ell(tau_s v)!=0)||v||.
```

Abstract determinant mean does not upper-bound this quantity.  The missing
Arakelov theorem would have to control the minimum quotient slope after every
literal sliding-block projection, or prove a structured uncertainty estimate
for the corresponding Toeplitz HN flag.  Standard average-slope and arithmetic
Riemann--Roch statements alone do not do this.

## 3. Inhomogeneous Siegel lemmas and Hermite--Pade

Fukshansky's theorem on points of small height outside a union of subspaces is
the correct logical shape for forcing a contact multiplier outside the zero
normal-gain subspace.  Over `Q`, its displayed bound is proportional to the
full subspace height `H(V)`, not `H(V)^(1/codim)`.  The paper also explains why
this dependence can be sharp when the forbidden subspace contains the first
successive minima:

- https://arxiv.org/abs/0808.2476

For the active contact lattice, the general codimension-`r` successive-minimum
estimate remains

```text
log lambda_(L-r+1)=O(log covol(V)/r)
                    =O(N^(31/20+o(1)) log N),
```

which is supercritical.  Absolute sparse-basis versions of Siegel's lemma
still control a basis or products of heights and do not force a short vector
in the prescribed nonzero normal class:

- https://arxiv.org/abs/2308.05827

The needed new statement is a **structured inhomogeneous Hermite--Pade
escape lemma** exploiting the confluent exponential matrix, not a general
avoidance theorem.

## 4. Commutative algebra and algebraic geometry

Syzygies, resultants, Hilbert functions, Macaulay matrices, and regularity are
directly relevant to the multi-multiplier Spencer rank problem.  They can
certify that several contact multipliers generate the full truncated contact
ideal and can quantify the finite-box quotient.  They do not by themselves
control primitive coefficient height or the augmented Smith denominator.

The correct combined target is:

```text
structured Hilbert-function surjectivity
+ fraction-free/Smith-normalized Hermite--Pade height.
```

## 5. p-adic, prismatic, and Iwasawa-type tools

Prisms, Nygaard filtrations, Breuil--Kisin modules, and integral p-adic Hodge
theory could organize a Bockstein contraction only after the literal
ordinary-jet module is equipped with a compatible delta/Frobenius operator.
No such structure has been constructed.  At present the verified object is a
finite log-Toeplitz module, and the missing class at overrun three is the
explicit `3/10` maximal-fan residue.  The immediate target is a second
non-maximal-difference fan, not an appeal to prismatic comparison.

## 6. Tools that are downstream or non-metric

Condensed/solid mathematics can improve exactness and completion bookkeeping,
but supplies no coefficient-height inequality by itself.  Ax--Schanuel and
o-minimality prove functional or unlikely-intersection statements; without a
new arithmetic specialization principle they do not imply Schanuel for
complex numbers.  Langlands, Shtuka, Galois deformation, motives, and
nonabelian Chabauty currently lack a natural object attached to the literal
jet lattice and therefore have no verified input to either gate.

## 7. Research priority

```text
1. multi-multiplier Spencer ideal + actual differential Toeplitz rank;
2. structured inhomogeneous Hermite--Pade escape/Smith height;
3. block-Toeplitz directional adelic escape inequality;
4. non-maximal second Bockstein fan at h=3;
5. only then rerun the same-object Roy/Schanuel assembly.
```

