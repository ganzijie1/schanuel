# Marked bi-place Iwasawa--Smith framework for Schanuel

Date: 2026-11-27

## 1. Verdict

Classical Iwasawa theory is useful for Schanuel only as a tower-and-control
language.  It does not presently supply the transcendence input.  In the
known literature the logical direction is normally the reverse: a weak
`p`-adic Schanuel conjecture is assumed to prove nonvanishing of regulators,
Strong Leopoldt statements, or assertions about Iwasawa modules.

The current T4 proof program needs information that ordinary characteristic
ideals deliberately discard:

```text
1. a distinguished finite terminal line (pseudo-null over Lambda);
2. the largest Smith factor and its marked coordinate, not only total length;
3. a pointwise comparison at one prescribed complex exponential point.
```

This report defines a new candidate tool, the
`MarkedBiPlaceIwasawaSmithTower` (MBIST).  Its finite algebraic consequences
are proved below.  The actual tower, higher-Fitting control theorem, and
Archimedean comparison are not yet constructed, so this is a precise research
framework rather than a proof of Schanuel.

## 2. What the literature actually gives

The following direction is documented.

- Calegari--Mazur formulate weak `p`-adic Schanuel and use it to imply a
  Strong Leopoldt genericity condition in their study of nearly ordinary
  deformations.
- Kuz'min assumes the `ell`-adic Schanuel conjecture to prove finiteness of a
  local/global universal-norm index and then obtains an Iwasawa-module
  consequence.
- Maksoud's generalized Iwasawa main conjectures and `p`-adic Stark
  regulators again use weak `p`-adic Schanuel to force regulator
  nonvanishing in higher rank; rank one is covered by Brumer-type linear
  logarithm results.

Thus existing Iwasawa theory can organize logarithms of algebraic units and
their norm-compatible towers.  It does not reverse these implications to
prove algebraic independence of arbitrary complex logarithms or arbitrary
complex exponential points.

Primary references:

- F. Calegari and B. Mazur, *Nearly Ordinary Galois Deformations over
  Arbitrary Number Fields*, arXiv:0708.2451.
- L. V. Kuz'min, *Local and global universal norms in the cyclotomic
  Z_l-extension of an algebraic number field*, Izv. Math. 82 (2018),
  DOI 10.1070/IM8653.
- A. Maksoud, *On generalized Iwasawa main conjectures and p-adic Stark
  conjectures for Artin motives*, arXiv:2103.06864.

## 3. Three exact no-go facts

### 3.1 The available half-rank system is not an infinite Iwasawa tower

For fixed `(q,B)`, half rank imposes

```text
T <= B floor(q/2).
```

Hence the valid T4 levels form a finite diagram.  Varying `q` or `B` changes
the Hasse lattices, and no norm-like surjective transition maps with bounded
kernel and cokernel have been proved.

### 3.2 A cyclic Lambda-module need not be additively cyclic

For `Lambda=Z_p[[X]]`, let

```text
M=Lambda/(p),             M_n=M/X^nM.
```

Then `M` is a cyclic torsion Lambda-module, control is exact, and
`char_Lambda(M)=(p)`.  Nevertheless

```text
M_n = (Z/p)^n
```

as an additive group.  Neither cyclicity over Lambda nor the invariants
`mu=1, lambda=0` select the maximal cyclic socle line.

### 3.3 Characteristic ideals and Fitt_0 lose the required data

A finite Lambda-module is pseudo-null over the two-dimensional regular local
ring Lambda.  Therefore adjoining `Lambda/(p,X)` does not change the
height-one characteristic ideal.  Even over `Z_p`, the groups

```text
(Z/p)^n       and       Z/p^n
```

have the same zeroth Fitting ideal `(p^n)` but different Smith filtrations.
The T4 terminal owner lives exactly in this discarded information.

## 4. Definition of the new tool

A `MarkedBiPlaceIwasawaSmithTower` consists of the following data.

### MBIST-1: an actual controlled tower

There are based integral complexes `C_n`, saturated relation lattices `N_n`,
finite quotients `G_n`, and surjective transition maps

```text
G_(n+1) -> G_n
```

which commute with the Delta-stable closure and preserve the actual
production, conormal, four-face, and owner labels.  The inverse limit is a
finitely generated module over a specified Noetherian completed operator
ring `Lambda_r=Z_p[[T_1,...,T_r]]`.

### MBIST-2: a marked finite-error line

The inverse system retains a compatible line

```text
L = Lambda_1/(p^e,T-a),       a in p Z_p,
```

or its multivariable analogue, together with a marked generator `ell` and a
terminal functional `rho(ell)=1`.  This line is kept as data rather than
removed up to pseudo-isomorphism.

### MBIST-3: higher-Fitting/Smith control

Specialization controls every determinantal divisor needed to recover the
Smith filtration, not merely `char` or `Fitt_0`.  At each finite layer it
proves

```text
G_n = L_n direct_sum K_n,
exponent(K_n) <= order(L_n)=p^e,
rho kills the relation kernel of the marked line.       (4.1)
```

This is a marked control theorem for the largest elementary divisor.

### MBIST-4: multivariate augmentation jets

For rank-two orbit geometry, the completed local algebra contains the actual
based quotient

```text
Z_p[[T_1,T_2]]/(T_1,T_2)^3
 = <1,T_1,T_2,T_1^2,T_1T_2,T_2^2>.
```

The Hasse owner is one and the ordinary `B3` factorial owner is four.  The
two operators must act as independent actual orbit directions, not as two
functions of one scalar translation.

### MBIST-5: a bi-place characteristic section

The marked Smith object is realized by one primitive determinant section
`delta_n` carrying both:

```text
- the finite-place higher-Fitting/owner data;
- the six-row complex Roy metric at the specified exponential point.
```

This is stronger than an equality of separately constructed characteristic
ideals or determinant lines.

### MBIST-6: anchored explicit reciprocity

A point-to-model formula controls the Green/divisor defect at the specified
Roy embedding:

```text
g_sigma(div delta_n)=o(N^(54/15)).                    (4.2)
```

Equivalently, an adelic atom at the Roy place may lose exponent strictly
less than `2/15`.  This is the Archimedean control theorem absent from
classical Iwasawa theory.

## 5. What is already proved from these axioms

### Marked finite-error control lemma

Under MBIST-2 and (4.1), `L_n` is a cyclic subgroup of order `p^e` and has
the exponent of `G_n`.  It is therefore a direct summand of the finite
abelian `p`-group `G_n`.  The terminal functional extends by zero on `K_n`.
This supplies the moving character required by the global antidifference
bridge.

### Rank-six augmentation lemma

The order-below-three augmentation quotient in MBIST-4 has rank six.  Its
ordinary derivative matrix on the six monomials is triangular with diagonal

```text
(1,1,1,2,1,2),
```

so the owner is exactly four.  A one-direction cyclic source can span only
`<1,N,N^2>` and therefore has `B3` rank at most three.  Embedding dimension
two is necessary and sufficient at the finite algebraic level.

### Conditional product-formula closure

MBIST-5 and MBIST-6 place the primitive finite owner and Roy-small determinant
on the same section.  The model height exponent is `52/15`, while the Roy
determinant gain is `54/15`; (4.2) leaves the strict `2/15` margin.  Combined
with the existing relation-conditioned determinant line and assembly gates,
this would close the current rank-two product-formula branch.

These implications are theorems about the stated interfaces.  None proves
that an MBIST exists for every hypothetical Schanuel counterrelation.

## 6. Why the obvious constructions still fail

The two-variable algebra itself is affordable: replacing the scalar box by
the square bivariate box gives positive source-volume margins `11/20` and
`8/15` in the two active parameter sets.  The failure is same-object
analytic attachment.

On degree-`A` polynomials, recovering the infinitesimal operator from a
translation requires the exact truncated logarithm through bandwidth `A`.
The current Roy translation range has `K<A`.  Extending it to `A` costs the
full confluent continuation exponent `a+b`, exceeding `u` by `9/20` in the
old tuple and by `1/3` in the reoptimized tuple.  Repackaging the scalar
source as a two-variable Iwasawa algebra cannot manufacture the second
analytic direction.

Likewise, ordinary model metrics cannot prove MBIST-6.  Primitive integral
polynomials of small global complexity can be arbitrarily small at a fixed
transcendental point.  The Green-defect bound must use the actual
relation-conditioned Roy section, not only degree, height, or primitivity.

## 7. Research targets created by the framework

The framework isolates three genuinely new theorems.

```text
MarkedSmithControl:
  construct transitions varying q or B and control the full higher-Fitting
  filtration plus the pseudo-null marked line.

ActualBivariateRoyControl:
  construct two independent actual orbit operators from the outset, with
  the bivariate coefficient lattice and subcritical Roy halo on one object.

BiPlaceExplicitReciprocity:
  identify the marked finite characteristic section with the complex Roy
  determinant and prove the anchored Green-defect bound.
```

The first is an Iwasawa-style invention, the second is a multivariate
transcendence construction, and the third is a new cross-place reciprocity
or metric theorem.  Classical Iwasawa theory supplies useful algebra inside
the first target but proves none of the three as stated.

## 8. Status

```text
CLASSICAL_IWASAWA_DIRECTLY_PROVES_SCHANUEL: FALSE
KNOWN_LITERATURE_DIRECTION: PADIC_SCHANUEL_IMPLIES_IWASAWA_RESULTS
CYCLIC_LAMBDA_MODULE_FORCES_ADDITIVE_CYCLICITY: FALSE
CHARACTERISTIC_IDEAL_SEES_MARKED_TERMINAL_LINE: FALSE
FITT_ZERO_DETERMINES_SMITH_FILTRATION: FALSE
MARKED_FINITE_ERROR_CONTROL_LEMMA: PROVED
BIVARIATE_AUGMENTATION_RANK6_MODEL: PROVED
ORDINARY_B3_FACTORIAL_OWNER: 4
MARKED_SMITH_CONTROL: OPEN
ACTUAL_BIVARIATE_ROY_CONTROL: OPEN
BIPLACE_EXPLICIT_RECIPROCITY: OPEN
SCHANUEL_PROVED: FALSE
```
