# RH-methodology audit of the generic-LCI conormal--Hasse route

Date: 2026-11-26

## 1. Verdict

The generic-LCI construction is a genuine algebraic advance, but its exact
scope is smaller than an update of any current `CRC-1` status bit.

For every fixed characteristic-zero relation prime `p`, it removes the false
requirement that the Roy derivation preserve `p`: after one localization away
from `p`, the relation quotient has a Koszul presentation and

```text
theta d_f-d_f theta=i_(theta f)
```

emits the non-tangent term as a labelled conormal face.  Exterior
anticommutation supplies all syzygy signs and Hasse prolongation supplies all
jet orders.  This closes a previously missing **localized relation-side
algebraic supplier**.

It does not yet emit a row with the `UniversalActualSaturatedEndpoint` object
key.  In particular, it supplies neither the original integral saturated
target nor a based comparison with the literal production/four-face endpoint.
Consequently

```text
generic-LCI localized algebraic search obstruction       strictly reduced;
CRC-1 subfields newly changed from OPEN to CLOSED         none;
UniversalActualSaturatedEndpoint                          OPEN;
CommonRoy active-consumer edge                            absent.
```

The correct methodological classification is therefore **real upstream
progress without an active-consumer closure**.

## 2. Object-key audit

The full endpoint consumer is keyed by

```text
(ell,z,p,theta,N,P_N;
 F_N,R_N^sat,Phi_N;
 production/relation/four-face labels, primitive constant,
 integral bases and saturation embedding).                         (2.1)
```

The generic-LCI supplier actually emits the smaller key

```text
(p; f_1,...,f_c,s;
 K(f) over Q[x]_s, exterior basis;
 theta,h,J_h(K(f)), conormal labels).                               (2.2)
```

Here `p Q[x]_s=(f_1,...,f_c)Q[x]_s` and `s notin p`.  The choices
`(f,s)` are legitimate fixed witnesses depending on `p`, but they are not
fields of (2.1), and no current based diagram forgets (2.2) into (2.1).
Such a diagram must record the witnesses even if the final mathematical
object is independent of their choice.

There are two integrality notions that must not be merged:

1. after clearing rational scalar denominators, the displayed Koszul and
   conormal matrices can have polynomial integer coefficients;
2. those matrices are a resolution of `R/p` only after inverting `s`.

The first fact does not imply the second over the original integer
polynomial lattice.  Globally, `K(f)` can retain homology or components
supported on `V(s)`.  Thus the phrase "integral signed complex" is safe only
as a coefficient statement, not as an actual-integral-resolution statement.

The direct matrix identity

```text
Tot(P tensor J_h(K(f)))^2=0
```

also does not identify this totalization with the actual production
endpoint.  Square-zero, equal rank, equal labels in a prototype, and
localized quasi-isomorphism are all weaker than the based object equality
required by (2.1).

## 3. Quantifier audit

The useful quantifier order is compatible with CommonRoy:

```text
forall p fixed before N,
  exists fixed (f,s,exterior basis) depending on p,
  forall admissible theta,
  forall sufficiently large N and the selected P_N,
  form the required Hasse cutoff and finite window.                  (3.1)
```

The localization is independent of `N` and may even be selected before
`theta`.  Constants are allowed to depend on `(z,p,theta)`, so no uniformity
over all primes is required.  This is a genuine quantifier improvement over
a window-by-window choice of a relation presentation.

However, (3.1) currently stops before the existential endpoint in the full
prefix.  It does not prove

```text
forall N >= N0, exists one K_N built from the same selected P_N
```

with all fields of (2.1).  In particular, `s(z)!=0` proves only that the
chosen analytic point survives localization.  It does not prove that the
constant is primitive in the original saturated lattice or that evaluation
intertwines an integral descent diagram.

## 4. Once-paid audit

"One fixed localization" and "one fixed charge" are different statements.
The localization witness is the polynomial `s`; the charge is the exponent,
support displacement, coefficient height, and evaluation distortion incurred
when powers of `s` are used to descend.

At the ideal level, finite generation gives a promising fixed fact.  From

```text
p R_s=(f)R_s
```

one can choose a fixed `k=k(p)` with

```text
s^k p subset (f) subset p.                              (4.1)
```

Hence there is a fixed polynomial isogeny between `R/(f)` and `R/p`: the
quotient map in one direction and multiplication by `s^k` in the other,
whose composite is multiplication by `s^k`.  Higher Koszul homology is also
finitely generated and killed by fixed powers of `s` after increasing `k`.

This shows why a once-paid descent theorem is plausible, but it is not yet
the required theorem.  A CommonRoy supplier must lift (4.1) to explicit
based chain maps and homotopies, preserve the labelled augmentation and all
returned faces, and control its truncations.  Multiplication by `s^k` sends
the constant label `1` to `s^k`, so primitivity and the cyclic constant
consumer do not follow formally.

Until that lift is emitted, the following costs have no typed global owner:

```text
fixed scalar-denominator clearing;
s-primary comparison exponent and support shift;
constant-line index caused by the comparison;
evaluation factor s(z)^k and its archimedean normalization;
any extra saturation torsion after attachment to production.
```

They may be charged once only after they share the actual endpoint and active
consumer.  The number of Hasse layers or relation cells must not multiply a
fixed comparison charge, but this prohibition is not itself a construction.

## 5. Active-consumer audit

The nearest intended consumer is the relation component of
`UniversalActualSaturatedEndpoint`; its first active downstream consumer is
`CommonRoyCertificate.CRC-1`.  The current workspace records the generic-LCI
result as a refinement, but no term-level/based map inserts it into `Phi_N`.

The separate relation-height result
`SCHANUEL-RELATION-HASSE-HCHANGE-SUPPLIER-AUDIT.md` cannot silently provide
that map.  Its object is a fixed localized **monic, t-saturated
Rees/Schreyer package** with a normal-form contraction.  Generic LCI supplies
a regular-sequence Koszul package after localization.  These are compatible
in principle, but they are not literally the same package, basis,
filtration, contraction, or localization witness.  Therefore:

```text
height of the displayed Hasse--Koszul differential       subcritical;
height of a separately supplied Rees/Schreyer contraction subcritical;
height of their based comparison on the actual endpoint   OPEN.
```

Calling both statements "localized relation Hasse height" is harmless only
if this three-way distinction is retained.  Matrix height alone does not
bound the augmented endpoint change `H_change`.

## 6. Minimal remaining theorem

The smallest theorem that turns generic LCI into a typed supplier is the
following.  It is narrower than all of `UniversalActualSaturatedEndpoint`,
but strong enough to create the presently absent consumer edge.

### BasedLCIDescentAttachment

Under the full outer prefix, choose `(f,s)` once from `p`.  Emit a fixed
integer clearing scalar `d`, a fixed exponent `k`, and finite-support based
chain maps/homotopies between:

```text
the original integral relation complex for p
and
the polynomial Koszul--conormal complex K(f),                         (6.1)
```

such that all of the following hold.

1. **Controlled composites.**  Both composites are explicitly homotopic to
   multiplication by `d s^k`, in the declared original bases; no inverse
   power of `s` occurs in an emitted integral matrix.
2. **Hasse naturality.**  The maps, homotopies and Cartan conormal face prolong
   to every required order and retain finite support with
   `o(N^u)` logarithmic height after the actual cutoff substitution.
3. **Literal attachment.**  Tensoring/totalizing with the actual production
   packet built from the selected `P_N` emits the literal production,
   relation, colour, jet, mode and returned-face labels of `Phi_N`, not an
   abstractly quasi-isomorphic complex.
4. **Augmentation.**  The comparison intertwines the actual evaluation row,
   identifies the constant-line image and records its exact finite index;
   it does not infer primitivity from `s(z)!=0`.
5. **Window and owner.**  Nested forward-closed windows restrict the same
   global maps; every `d`- and `s`-primary cost has one typed owner, and the
   returned block is emitted rather than erased by localization.

After this theorem, generic LCI would genuinely close the relation-descent
and relation-attachment portion of the first blocker.  It would still not by
itself close actual saturation, primitive constant, returned-face
cancellation, the production coupling `C_N`, or the same-object weighted
Gram.  Those fields must then be proved on the emitted endpoint.

## 7. Failure loops prevented by the RH methodology

The RH same-object, local-to-global, saturation-first, once-paid and active-
consumer disciplines rule out the following recurring loops.

| Failure loop | Invalid inference | Required repair |
|---|---|---|
| localization loop | `R_s` exactness implies the original integral quotient | emit `d s^k` based descent and the exceptional support |
| coefficient/object loop | integer polynomial entries make `K(f)` an integral resolution of `R/p` | distinguish coefficient integrality from global exactness |
| square-zero loop | the Hasse totalization is a complex, therefore it is the actual endpoint | give literal based attachment to `Phi_N` |
| fixed-localizer loop | fixed `s` means zero or constant descent cost | record exponent, support, constant index and evaluation factor |
| height loop | small differential matrices imply a small comparison homotopy | bound the actual based maps and augmented shear |
| package-drift loop | Koszul LCI and monic Rees/Schreyer results share the name "relation factor" | provide a based comparison with one object key |
| point-survival loop | `s(z)!=0` implies primitive integral augmentation | prove an integral augmentation on saturated `H_0` |
| truncation loop | a global localized resolution restricts to actual Roy windows | prove forward closure and returned blocks in the same labels |
| consumer loop | a theorem recorded in an audit is used by CRC-1 | exhibit the actual map into the CRC-1 endpoint family |

These are failure certificates, not impossibility results.  In particular,
(4.1) suggests a concrete route to the missing fixed-cost descent.

## 8. Reconciliation with current files

The authoritative first-blocker audit and JSON are consistent: they keep
all six unresolved `CRC-1` fields open and describe generic LCI as a localized
refinement.  `T4-ACTUAL-LOWER-LIFT-STENCIL-AUDIT.md` is also reconciled: it
explicitly says only the localized relation-side lift is closed.

The following statements require scope annotations when cited together:

1. `T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md` calls `J_h(K(f))` an "integral
   signed relation/conormal complex".  Read this as integer-coefficient
   matrices after scalar clearing, not as an integral resolution of `R/p`.
2. Its relation-side subcritical matrix-height statement does not equal the
   Rees/Schreyer contraction-height statement and does not close `H_change`.
3. Older toy conormal audits still say that they do not prove an arbitrary-
   prime theorem.  That remains true of those artifacts; the newer theorem
   changes only the localized relation-side algebra, not their actual-window
   or integral-endpoint verdicts.
4. `T4-BIR-APPLICABILITY-AUDIT.md` and the IFA localization ledger remain
   correctly open at integral descent, full four-face attachment and the
   cyclic consumer.  Generic LCI does not contradict their no-go examples.

Thus there is no justified broad status contradiction, but there are two
high-risk wording joins: "integral complex" and "localized relation Hasse
height".  Both must carry their exact object qualifiers.

## 9. Final status

```text
arbitrary-prime localized regular-sequence presentation       CLOSED;
localized conormal Cartan/Hasse coherence                      CLOSED;
generic-LCI coefficient-matrix height                          CLOSED;
based integral LCI descent and actual production attachment    OPEN;
active CRC-1 consumer edge                                     OPEN;
UniversalActualSaturatedEndpoint                               OPEN;
same-object weighted Gram / Gate I / Schanuel                  OPEN.
```

This verdict follows the RH methodology: progress is credited at the exact
supplier layer where it occurs, while object change, localization cost and
missing active consumption remain explicit.
