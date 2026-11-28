# T4 global saturated-resolution descent audit

Date: 2026-11-26

## 1. Verdict

Route B is algebraically valid for the abstract fixed relation factor.  Put

```text
A=Z[x_1,...,x_n],   R=Z[1/D],   P=p intersect A,
P_R=(J_R:s^K)
```

after the fixed saturation exponent and coefficient localization have been
chosen.  Instead of differentiating a comparison containing `s^(-1)`, compute
one homogeneous monic Groebner/Schreyer model of `P_R` itself.  Its matrices are
polynomial, so Hasse prolongation has no `s^(h)` support collar.  The two existing
theorems then give, conditionally on this global package,

```text
fixed based polynomial resolution + all-order square zero;
shift-correct finite-window normal-form contraction;
one clearing factor D^L(T), L(T)=O_p(T), for every jet order;
the labelled constant and the order-zero evaluation augmentation.
```

The package exists for every fixed rational relation prime after enlarging `D`.
This closes an **abstract localized relation-factor supplier**.  It does not
identify that supplier with the literal production/four-face complex.  It also
does not turn the localized contraction into an integral splitting over `Z`, nor
does it supply full componentwise jet evaluation, the actual coupling `C_N`, or
the weighted Gram comparison.  Hence CRC-1 and Gate I remain open.

## 2. Existence of the global monic package

Let `I subset Q[x_1,...,x_n]` be any fixed ideal.  Choose its reduced Groebner
basis `G_Q` for a fixed degree-compatible term order.  It is monic and has only
finitely many rational coefficients.  After inverting one integer `D`, all
coefficients and all coefficients in the finite Buchberger reduction identities
belong to `R`.  The same list is therefore a monic Groebner basis over `R`.
Consequently

```text
R[x]=I_R direct-sum Span_R{standard monomials}.       (2.1)
```

This statement applies directly to the already computed fixed ideal
`P_R=J_R:s^K`; the colon operation is not repeated inside any finite window.

For filtered work, homogenize `P_Q`, or equivalently take its `t`-saturated
homogeneous Rees ideal first, compute a monic homogeneous Groebner basis over
`Q`, and enlarge `D` once more.  Schreyer's construction gives a fixed exact
graded based free resolution over `R`.  It need not be minimal.  Monic division
and recursive Schreyer division give the standard-monomial retraction and a
graded contracting homotopy exactly of the kind assumed in
`T4-BIR-HASSE-CONTRACTION-EXISTENCE.md`.

There is no claim here that a preselected integral generating list of `P` is
already monic.  Changing to `G_Q` is a fixed relation-side basis/model choice
over `R`; comparison with the original integral production labels is a separate
map and is not supplied by Groebner existence.

## 3. Why the denominator exponent is linear

There are finitely many homogeneous rewrite rules.  Because their leading terms
strictly dominate every tail term, one may choose a positive integral comparison
weight which strictly decreases on every rule.  Multiplication by a monomial
adds the same weight to both sides.  On a cumulative degree-`T` window the total
weight is `O_p(T)`, so every reduction path has `O_p(T)` steps.

Each fixed rule loses at most a fixed `D`-adic valuation.  The finitely many
resolution matrices can first be made integral by fixed scalar basis rescalings
in their homological degrees; this changes the exponent below by only a fixed
constant.  Thus one common
factor

```text
D^L(T),   L(T)=O_p(T),                               (3.1)
```

clears the normal-form projection, section and Schreyer homotopy on the whole
window.  This is a maximum-path estimate, not a product over the number of
monomials.  Applying the connection-Hasse functor to the already established
homotopy identity introduces no additional denominator power.  Therefore the
same (3.1) works simultaneously through every jet order allowed by the Roy
height ledger.

This conclusion uses the monic global package.  `T4-ARBITRARY-RESOLUTION-HASSE-
PROLONGATION-THEOREM.md` alone proves only functorial square-zero; an arbitrary
free resolution does not come with a controlled contraction.

## 4. What happens to the localization polynomial

The base equality

```text
P_R=J_R:s^K                                             (4.1)
```

uses one fixed `K`.  Route A prolongs localized comparison maps and can create
`s^(-kappa-h)`, hence an `O(h deg(s))` support collar.  Route B uses (4.1) only
to determine the fixed global ideal, then discards `s` from the resolution
matrices.  Hasse derivatives of those polynomial matrices have support governed
by their fixed degrees and the Roy connection, not by multiplication by `s^h`.

For example, with `P=(x)`, `J=(xy)` and `s=y`, the local Koszul generator `xy`
resolves the wrong global quotient until saturation.  The global saturated
resolution is simply multiplication by `x`; differentiating it never creates a
power of `y`.  This proves that the support obstruction in the localized Koszul
route is avoidable, not intrinsic to the prime.

## 5. Four coefficient levels

### 5.1 Over `Q`

The monic package, exact resolution, normal forms and contraction exist without
finite-place bookkeeping.  This level says nothing about the integral lattice.

### 5.2 Over `R=Z[1/D]`

After one fixed enlargement of `D`, the same package is based, monic and exact.
The quotient has the standard monomials as an `R`-basis.  The constant standard
monomial is fixed by the normal-form projector.

### 5.3 On chosen cleared `Z` lattices

Choose the fixed scalar rescalings just described and use the resulting based
`Z` sublattices of the global resolution.  These are relation-side lattices
underlying the monic package; they are **not** yet the original production-label
lattices.  Put `H_T=D^L h_T` and `widehat(P)_T=D^L P_T`.  Clearing (3.1) gives an
integral labelled identity, not an integral splitting:

```text
d H_T+H_T d=D^L id-widehat(P)_T.                       (5.1)
```

Primes dividing `D` may support homology or cokernel.  Their exponent is bounded
by the displayed `D^L`, but their determinant contribution may grow with rank.
Thus `D^O(T)` is a finite-place isogeny label, not permission to call the
complex primitively split over `Z`.

The elementary relation `2x-y` makes this sharp.  Normal form replaces
`x^a` by `y^a/2^a`, so a degree-`T` window requires `2^T`, even though the
relation and its integral one-step resolution are fixed.

### 5.4 Evaluation

Evaluation at the selected point factors through `R[x]/P_R` and fixes the
constant.  For a non-tangent Roy derivation, the connection-Hasse contraction
has the valid augmentation

```text
epsilon_h=epsilon composed with projection to jet order zero.              (5.2)
```

It kills prolonged boundaries and preserves the labelled constant.  It is not
the full row of all orbit-jet evaluations.  Such a row must retain the conormal
returned face and be compared to the literal production endpoint separately.

## 6. Exact audit of the two existing theorems

| Required item | Existing status | Route-B conclusion |
|---|---|---|
| Hasse square-zero for a fixed free resolution | proved | sufficient |
| Controlled contraction of a monic Schreyer package | proved conditionally | sufficient after Section 2 supplies the package |
| No `s^h` support expansion | not stated there | proved by resolving `P_R` rather than prolonging the localized comparison |
| One `D^O(T)` clearing factor for all jet orders | proved conditionally | sufficient on the chosen cleared relation lattices as an isogeny identity |
| Constant standard monomial | proved | sufficient for constant augmentation |
| Full componentwise jet evaluation | explicitly excluded | still missing |
| Exact primitive descent at primes dividing `D` | explicitly excluded | still missing; generally false without extra hypotheses |
| Literal production/four-face attachment | explicitly excluded | still missing |
| Actual `C_N`, augmented null-homotopy and Gram | absent | still missing |

Therefore the existing results are enough for an arbitrary fixed prime's
**abstract based Hasse relation contraction with constant augmentation over
`Z[1/D]`, together with an integral `D^O(T)` identity**.  They are not enough
for the same assertion on the complete actual endpoint.

## 7. Minimal missing theorem for the proof programme

The remaining statement is not another existence theorem for a free resolution.
It is the following comparison theorem on the actual object.

> **Production-labelled global-resolution attachment.**  For the global monic
> saturated resolution above and every Roy window, emit a forward-closed based
> comparison to the actual production/four-face relation block such that:
>
> 1. it fixes the primitive constant and intertwines the order-zero evaluation;
> 2. it emits the non-tangent conormal returned faces, rather than quotienting
>    them away;
> 3. its source/target collars are `O_p(T)` and contain no `h deg(s)` term;
> 4. after the already charged `D^O(T)` isogeny, the comparison and its inverse
>    have logarithmic `1`-norm `O_p(T+h log(T+h+2))`;
> 5. in the resulting original bases it displays `P_N,C_N,R_N` and gives the
>    evaluation-compatible labelled null-homotopy of `C_N`.

Items 1--4 would attach Route B to the finite-owner DAG.  Item 5 is exactly the
remaining extension-block supplier needed for `H_change` and the weighted Gram.
Neither arbitrary-resolution prolongation nor abstract monic division proves
this comparison, because both are invariant under uncontrolled based changes.

## 8. Low-memory checker

Run

```text
python computations/t4_global_saturated_resolution_descent.py
```

It verifies exact finite-window contractions for the saturated pair
`(J,s)=((xy),y)` using the global ideal `(x)`, checks connection-Hasse identities
through jet order four with no `y^h` collar, and independently verifies the sharp
`2^T` clearing growth for `2x-y`.  These computations test the two distinctions
used in the audit; they do not instantiate the literal production attachment.
