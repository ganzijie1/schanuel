# T4 moving principal Hasse thickening return audit

Date: 2026-11-27

## 1. Verdict

The non-tangent production translation does not act on the static quotient
`S/(f^h)`, but it does give an exact integral isomorphism from the static
thickening to the corresponding **moving** thickening.  For

```text
S=Z[U,V],       f=V-U^2,       T_m=Z[t]/(t^(m+1)),
tau_t(U)=U+t,   tau_t(V)=V,
```

put

```text
f_t=tau_t(f)=f-2Ut-t^2.
```

Then translation induces

```text
(S/(f^h)) tensor T_m  --isomorphism-->  S[t]/(t^(m+1),f_t^h),   (1.1)
```

with inverse induced by `U->U-t`, `V->V`.  This is integral, compatible with
every leading `t`-prefix, and preserves Smith/exterior content because it is
an actual based algebra isomorphism.  It is the correct algebraic replacement
for the impossible same-endpoint graph arrow.

The first Hasse coefficients are

```text
D_0 f=f,       D_1 f=-2U,       D_2 f=-1.
```

At `(U,V)=(3,9)`, `D_1f=-6`, exactly the earlier conormal obstruction.  Thus
the obstruction is not removed; it is carried as the velocity of the moving
relation.  The formal graph cocycle is the first-order linearization of
(1.1), while (1.1) retains the whole relation quotient and its Smith data.

This closes the principal-model **algebraic moving return**, not the literal
Schanuel endpoint.  It remains to identify the emitted production/four-face
complex with this moving thickening, attach the independent Roy-small inputs,
and compare its filtered determinant/Gram with the actual T2 consumer.

```text
STATIC_THICKENING_PRODUCTION_HS_ENDOMORPHISM: FALSE
MOVING_THICKENING_TRANSLATION_ISOMORPHISM: PROVED
INTEGRAL_PREFIX_COMPATIBILITY: PROVED
PARABOLA_FIRST_CONORMAL_VELOCITY: -6
MOVING_RETURN_PRESERVES_RELATION_SMITH_DATA: PROVED
FORMAL_GRAPH_IS_FIRST_LINEARIZATION_NOT_SAME_ENDPOINT: TRUE
LITERAL_T4_FOUR_FACE_MOVING_IDENTIFICATION: OPEN
MOVING_ROY_SMALL_MULTI_AUXILIARY_ATTACHMENT: OPEN
MOVING_WEIGHTED_EXTERIOR_PRODUCT_FORMULA: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact moving isomorphism

The map `tau_t` is an automorphism of `S tensor T_m`; its inverse is
`tau_(-t)`.  It sends the ideal `(f^h)` to `(f_t^h)`, proving (1.1).  Unlike
adjoining `[M_f;I]`, this operation does not replace a cokernel.  It transports
the complete ideal and therefore transports every presentation matrix by
invertible source and target changes.

Reduction modulo `t^(a+1)` commutes with both maps.  Hence the isomorphisms
for `m=0,1,...` form literal leading prefixes.  The coefficient of `t^k` is
the `k`-th Hasse--Schmidt component.  This agrees with the standard
Hasse--Schmidt interpretation as an algebra map into a truncated polynomial
ring.

For the parabola, it is useful to use `F=V-U^2` as a normal coordinate.  The
automorphism and its inverse are

```text
tau_t:    U |-> U+t,   F |-> F-2Ut-t^2,
tau_t^-1: U |-> U-t,   F |-> F+2Ut-t^2.              (2.1)
```

Direct substitution proves both compositions are the identity.  Formula
(2.1) is integral and triangular in the `t`-adic filtration.

## 3. Why the static quotient fails

If translation descended to `S/(f^h)`, then `tau_t(f^h)` would vanish modulo
`f^h`.  Already its linear coefficient is

```text
D_1(f^h)=h f^(h-1)(-2U),                             (3.1)
```

which is generally nonzero modulo `f^h`.  Hence a non-tangent production
direction cannot be represented by a Hasse--Schmidt endomorphism of the
static thickening.  This is exactly why an attempted same-endpoint cocycle
had to change the cokernel.

The moving target avoids (3.1): its defining ideal is `tau_t(f^h)` itself.
The inverse translation then returns the entire moving ideal, rather than
projecting away the conormal layers as `S/(f^h)->S/(f)` would do.

## 4. Relation to jets and divided powers

Narvaez-Macarro's Hasse--Schmidt/divided-power formalism identifies a
Hasse--Schmidt derivation with the corresponding algebra homomorphism into a
truncated polynomial ring and maps divided powers of integrable derivations
to the associated graded ring of differential operators.  Vojta's jet
formalism supplies the corresponding higher-differential algebras, quotient
exact sequences and compatibility with etale localization.  These results
justify the object type used here; the isomorphism (1.1) itself is proved by
the explicit polynomial automorphism and does not depend on a black-box
existence theorem.

References:

- L. Narvaez-Macarro, *Hasse--Schmidt derivations, divided powers and
  differential smoothness*, Ann. Inst. Fourier 59 (2009), 2979--3014,
  doi:10.5802/aif.2513.
- P. Vojta, *Jets via Hasse--Schmidt derivations*, in Diophantine Geometry
  (2007), 335--361, arXiv:math/0407113.

The literature does not supply the Schanuel-specific endpoint comparison or
weighted product formula.  Those remain explicit new obligations.

## 5. Height and finite-prefix budget

Expanding (2.1) through production order `m` and thickening order `h` uses
binomial coefficients and powers of the fixed-degree polynomial `2U`.  For
`h,m<=N^(rho+o(1))`, the logarithmic coefficient height is

```text
O((h+m)log(h+m))=O(N^rho log N)=o(N^u)
```

whenever `rho<u`; this includes the current parameters.  The algebraic
moving return therefore has no exponent obstruction.  This does not bound
the reciprocal angle of the eventual T2 weighted comparison.

## 6. Exact next theorem

The next same-object statement is `MovingInfinitesimalHasseReturn`:

1. identify the literal arbitrary-relation production/conormal/four-face
   prefixes with the moving thickening and its inverse translation;
2. show that the mixed right actions `A_k` are precisely the coefficient maps
   induced by that stratification;
3. carry the independent raw Roy-small polynomials through the moving map;
4. construct primitive exterior minors whose inverse translation returns all
   relative conormal content once;
5. identify the transported weighted form with the actual rank-28 T2 object
   at subcritical condition cost.

This theorem refines `HigherInfinitesimalConormalReturn`: the principal
algebraic transport is now explicit, while literal endpoint, analytic and
metric clauses remain open.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_moving_principal_hasse_thickening_return.py
```

The checker verifies the translation and inverse through exact symbolic
composition, all leading prefixes through order eight, the relation-ideal
transport through thickening order six, the `-6` first velocity, failure of
static descent and the subcritical exponent inequality.
