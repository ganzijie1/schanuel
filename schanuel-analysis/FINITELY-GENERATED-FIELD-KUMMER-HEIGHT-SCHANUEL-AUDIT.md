# Finitely generated field, Kummer, and height audit for Schanuel

Date: 2026-11-27

## Scope and verdict

Let

    t = (t_1,...,t_n) in C^n,
    z_i = exp(t_i),
    K = Q(z_1,...,z_n) subset C,
    P = (z_1,...,z_n) in G_m^n(K).

This audit asks whether divisor valuations, a product formula, finitely generated
field heights, and Kummer/1-motive theory put the algebraic and analytic sides of
an arbitrary Schanuel input on one object with a usable L1/L2 comparison.

The answer is split.

* **Closed algebraic layer.**  After choosing an arithmetic model and a
  polarization, `K` has a measured set of places satisfying the product formula.
  Every torus character `chi_m(P) = product z_i^(m_i)` has divisor data and a
  global height on this same algebraic object.
* **Useful specialization layer.**  After localizing a finite type ring so that
  the chosen `z_i` are units, good specializations that are injective on the
  entire unit group preserve all multiplicative relations among the `z_i`, not
  merely a fixed finite list.
* **Open/negative analytic layer.**  None of those data remembers the chosen
  logarithms `t_i`.  The transformation `t_i -> t_i + 2*pi*i*k_i` leaves `K`,
  `P`, every algebraic divisor, Kummer extension, and Moriwaki height unchanged.
  It changes linear forms in the `t_i`.  Thus no invariant of `(K,P)` alone can
  control the selected logarithm branches.

Consequently this package is a credible **algebraic L1 supplier** and a
specialization tool.  It is not an L1/L2 same-object closure for Schanuel and it
does not prove Schanuel's conjecture.

## 1. Exact input type

`K` is a finitely generated extension of `Q`, even when the `z_i` are
transcendental.  Its transcendence degree is at most `n`, and in the Schanuel
problem it is generally not a number field.  Number-field theorems cannot be
applied to it without a separate specialization or extension argument.

There are three objects which must not be conflated:

1. the field and torus point `(K,P)`;
2. the distinguished inclusion `sigma_0: K -> C` supplied by the actual values
   `z_i`;
3. a chosen lift `t in Lie(G_m^n)(C) = C^n` with `exp(t)=P`.

The map from item 3 to item 2 has kernel `(2*pi*i*Z)^n`.  Kummer theory is built
from item 1; a complex Hodge realization can see an extension/lattice, but a
specific lift still requires extra branch data.

## 2. What the finitely generated field product formula actually gives

Choose a normal, flat, projective arithmetic variety `B` over `Spec Z` with
function field `K`, together with nef Hermitian line bundles
`H_1,...,H_b`, where `b = trdeg_Q K`.  Burgos Gil--Philippon--Sombra make the
associated measured place space explicit.  Its finite part contains codimension
one subvarieties `V` of `B`, with absolute values built from `ord_V`; its
archimedean part is a generic subset of `B(C)` equipped with the measure

    mu_infinity = c_1(H_1) wedge ... wedge c_1(H_b).

Their Proposition 1.2 states, for every `gamma in K^*`,

    integral_M log |gamma|_w d mu(w) = 0.

Theorem 2.4 identifies the arithmetic-intersection height with the integral of
local heights over this measured place space.  For `P^n(K)`, Example 2.2 gives
the familiar integral of `log max |gamma_j|_w`.  Section 3 treats split tori and
integrates their local roof functions.

This is a genuine same-object statement at the algebraic level.  For every
`m in Z^n`, set

    gamma_m = chi_m(P) = product_i z_i^(m_i) in K^*.

The finite valuations `ord_V(gamma_m)`, the archimedean local functions, and the
global height all belong to `gamma_m`; the product formula prevents counting a
principal divisor as independent mass at each place.

### Dependence on auxiliary data

The measured place space and height require `B` and the polarization.  Moriwaki
proved height theory, Northcott-type finiteness under suitable polarizations,
and related arithmetic results over finitely generated fields.  That does not
make the polarization canonical for an arbitrary tuple `(z_i)`.  A Schanuel
argument must specify one choice and prove all constants and comparison maps are
uniform under that choice; it cannot write `h_K` as if no model were involved.

## 3. L1 is present; the required L2 is not

A natural algebraic L1 record for `gamma_m` is

    sum_V weight(V) |ord_V(gamma_m)|

together with the positive archimedean logarithmic part.  Projective/Moriwaki
heights have this `log max` or positive-part character.  The product formula and
local-height integral are therefore well adapted to paying divisor losses once.

One may artificially form a square integral

    integral_M |log |gamma_m|_w|^2 d mu(w),

when it is finite, but the cited height theorem neither identifies this with the
Moriwaki height nor supplies the positive-definite Gram estimate needed by the
current Schanuel L1/L2 interface.  In particular:

* product formula is a signed first-moment cancellation;
* height is essentially an L1/log-plus quantity;
* no cited theorem converts it uniformly to a quadratic norm on the selected
  complex logarithms `sum m_i t_i`.

Calling the height itself an L2 energy would therefore be a type error.

## 4. Kummer and 1-motive contribution

A 1-motive has the form `[L -> G]`, with `L` a lattice and `G` semiabelian.  For
the present toric input one can use a map from a lattice generated by formal
labels to `G_m^n`, whose images are the chosen torus points.  Division points and
torsion then produce Kummer extensions and Galois representations.  This is the
right language for saturation, torsion, and multiplicative dependence.

The available theorem must be typed by its base field.  For example,
Perissinotto--Perucca (2023) compute degrees of torsion--Kummer extensions for a
finite product of one-dimensional tori **over a number field**.  It is evidence
for the algebraic mechanism, not a theorem already valid for arbitrary
`Q(z_1,...,z_n)`.  A direct finitely-generated-field analogue or a justified good
specialization is still required before importing its degree bounds.

Kummer data can detect whether a character evaluates to torsion or to `1`, but
it does not distinguish logarithm lifts.  If

    chi_m(P) = 1,

then for chosen logarithms only

    sum_i m_i t_i in 2*pi*i*Z

follows.  The integer winding number is invisible in `P`.

## 5. Decisive branch no-go

For any `k in Z^n`, put

    t'_i = t_i + 2*pi*i*k_i.

Then `exp(t'_i)=exp(t_i)`.  Hence all of the following are identical for `t` and
`t'`:

* `K` and its arithmetic models;
* the torus point `P` and all character values `chi_m(P)`;
* all divisors, product formulas, and Moriwaki heights;
* all division fields and Kummer/1-motive representations constructed from `P`.

But for a coefficient vector `a`,

    sum_i a_i t'_i - sum_i a_i t_i
      = 2*pi*i * sum_i a_i k_i,

which is generally nonzero.  This proves a precise impossibility statement:

> No function of `(K,P)` alone can bound or recover a branch-sensitive linear
> form in the chosen `t_i` in a way that separates all lifts.

This is not merely an absent citation.  Extra data are logically necessary.
Enlarging to `Q(t_i,z_i)` stores the lifts as field elements, but the equations
`z_i=exp(t_i)` are not algebraic equations in that field.  Heights on the enlarged
field still do not supply the missing exponential-graph theorem.

## 6. Distinguished complex embedding is not controlled pointwise

The chosen tuple embeds `K` into `C`, but the BPS/Moriwaki height integrates over
a measured family of archimedean places.  In positive transcendence degree these
places are points of a complex arithmetic model, and the measure is induced by
Chern forms.  BPS note that hypersurfaces have measure zero.  A single selected
complex realization is therefore not a positive atom in this construction.

An integral bound does not bound an arbitrary point value without a separate
regularity, submean, or local-to-global inequality.  None of the cited height or
Kummer results supplies such an inequality for the distinguished `sigma_0`, much
less for a chosen logarithm above it.  The following inference is invalid:

    small global height => small |sum a_i t_i| at the chosen embedding.

To make it valid one would need a new theorem tying a neighborhood of
`sigma_0`, with quantitative measure and regularity, to the branch-sensitive
analytic linear form.

## 7. Specialization: stronger algebraically, still insufficient analytically

There are two different specialization claims.

### 7.1 Arbitrary specialization can create fake relations

For `K=Q(u)`, the generic element `u` is not `1`, while specialization at `u=1`
makes the relation `u=1` true.  More generally, if `chi_m(P)-1` is a nonzero
rational function, it can vanish on a proper special fibre.  Thus an arbitrary
specialization need not reflect generic multiplicative relations.

True generic relations do specialize wherever all terms are defined; the
converse is the dangerous direction.

### 7.2 Good specialization can preserve the whole chosen unit group

This danger is not absolute.  Put the finitely many `z_i` and `z_i^-1` into an
integrally closed finite type ring `R subset K` by localization.  Corvaja's
Section 2 records that `R^*` is finitely generated and calls a specialization
`R -> Qbar` good when it is injective on `R^*`.  Using Masser's specialization
theorem, Corollary 2.4 gives a non-thin supply of such good specializations.

For `U=<z_1,...,z_n> subset R^*`, injectivity implies

    product z_i^(m_i)=1 in K
      iff
    product z_i(x)^(m_i)=1 in Qbar

for every `m in Z^n`.  This preserves the complete multiplicative relation
lattice of `U` in one step.  It is materially stronger than avoiding finitely
many zero loci.

The limits are equally important:

* the specialized `z_i(x)` are new algebraic numbers, not the original complex
  values when those are transcendental;
* the theorem does not select complex embeddings of the residue fields close to
  `sigma_0`;
* it does not choose compatible logarithms or preserve winding integers;
* it gives no uniform comparison between the specialized number-field heights
  and a branch-sensitive analytic norm of the original `t_i`;
* number-field Kummer degree estimates still require their own hypotheses after
  specialization.

Thus good specialization closes the **fake multiplicative relation** issue for
the selected finitely generated subgroup, but not the exponential/logarithmic
relation issue required by Schanuel.

## 8. Candidate interface and exact failure point

The strongest justified interface is:

    input P in G_m^n(K)
      -> character gamma_m = chi_m(P)
      -> divisor vector plus archimedean local functions
      -> product formula / global Moriwaki height
      -> optional good specialization preserving Rel_Z(P).

This can serve as a denominator owner for polynomial, resultant, character, or
torsion certificates built from the `z_i`.  It can also prevent local valuation
costs from being paid independently at every divisor.

The unavailable arrow is

    algebraic height/divisor record of chi_m(P)
      -/-> quantitative norm of the chosen sum m_i t_i.

Even the zero test lands only in `2*pi*i*Z`, and branch shifts prove that no
construction depending only on `P` can repair it.

## 9. Gate ledger

| Gate | Status | Reason |
|---|---|---|
| `K=Q(exp t_i)` is a finitely generated field | closed | elementary field generation |
| measured places and product formula on `K` | closed after model/polarization | BPS Proposition 1.2 / Gubler framework |
| global height as integral of local heights | closed after metrics | BPS Theorem 2.4; Moriwaki theory |
| torus character and divisor are the same algebraic object | closed | `chi_m(P) in K^*` |
| canonical polarization attached only to arbitrary input | open | auxiliary arithmetic model is required |
| Kummer detection over number fields | known under stated hypotheses | Perissinotto--Perucca and predecessors |
| same quantitative Kummer theorem over arbitrary `K` | not supplied here | base-field mismatch |
| arbitrary specialization preserves relations | false | `u -> 1` counterexample |
| good specialization preserves all relations in chosen `U` | closed | injectivity on `R^*` |
| global height controls distinguished complex point | open / not implied | integral has no pointwise bound |
| `(K,P)` controls selected logarithm branch | impossible without extra data | `2*pi*i*Z^n` branch invariance |
| positive-definite L2 Gram on selected logarithms | open | no cited comparison theorem |
| Schanuel conclusion | open | missing analytic/exponential bridge |

## 10. Research consequence

Keep this package as a supporting supplier, with the following contract:

1. use finitely generated field heights to own algebraic divisor losses of
   certificates in the `z_i`;
2. use good specialization when a number-field theorem is needed and explicitly
   verify its post-specialization hypotheses;
3. never infer pointwise control at the original embedding from the global
   height integral;
4. carry logarithm lifts or winding data as a separate analytic object;
5. require a new comparison theorem before claiming an L1/L2 same-object loop.

The most useful new target is therefore not another Kummer degree calculation.
It is a branch-aware local-to-global inequality coupling an algebraic certificate
in `P` to a neighborhood of the distinguished complex embedding and to an
explicit lift in the exponential covering.  The branch no-go shows that such a
theorem must contain data beyond `(K,P)`.

## Primary and authoritative sources

1. A. Moriwaki, *Arithmetic height functions over finitely generated fields*,
   Invent. Math. 140 (2000), 101--142.
   https://arxiv.org/abs/math/9809016
2. J. I. Burgos Gil, P. Philippon, M. Sombra, *Height of varieties over
   finitely generated fields*.  Proposition 1.2 gives the measured product
   formula; Theorem 2.4 gives the local-height integral.
   https://www.maia.ub.edu/~sombra/publications/FG_Fields/FG_Fields.pdf
3. W. Gubler, *Local and canonical heights of subvarieties*, Ann. Sc. Norm.
   Super. Pisa (5) 2 (2003), 711--760.  BPS identifies Example 11.22 as the
   finitely generated function-field product-formula construction.
4. P. Corvaja, *Rational fixed points for linear group actions*, Ann. Scuola
   Norm. Sup. Pisa (5) 6 (2007), 561--597.  See Definition 2.2, Lemma 2.3 and
   Corollary 2.4 for good specialization and the Masser input.
   https://www.numdam.org/item/ASNSP_2007_5_6_4_561_0/
5. F. Perissinotto, A. Perucca, *Kummer theory for products of
   one-dimensional tori*, Publ. Math. Besancon (2023), 109--119.  Its stated
   base field is a number field.
   https://www.numdam.org/articles/10.5802/pmb.51/
6. C. Bertolin, *The Mumford--Tate group of 1-motives*, Ann. Inst. Fourier 52
   (2002), 1041--1059, for the complex 1-motive framework.
   https://www.numdam.org/item/AIF_2002__52_4_1041_0/

## Reproducibility note

`check_finitely_generated_field_kummer_height_schanuel_audit.py` checks that
the source/status anchors are present and illustrates the two elementary
counterexamples.  It does not verify the cited theorems and is not evidence for
Schanuel.
