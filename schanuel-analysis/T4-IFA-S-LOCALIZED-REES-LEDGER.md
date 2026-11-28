# T4/IFA: finite localization and the labelled constant endpoint

Date: 2026-11-25

## 1. Verdict

Replacing a global `Z`-saturation by a finite `S`-lattice is viable for the
relation resolution, but only with an explicit valuation ledger and an
integral constant-line consumer.  Localization alone is not a BIR theorem:
it forgets exactly the primary information which BIR-7 must deliver.

For a fixed rational prime ideal and a fixed positive filtration, one can
choose a nonzero integer `D` and put `R=Z[1/D]` so that:

```text
S_IFA_1_MONIC_STANDARD_BASIS             PROVED
S_IFA_2_GRADED_SCHREYER_RESOLUTION       PROVED
S_STRAND_METRIC_LOG_HEIGHT               O_p(T+log r_T)
S_NEGATIVE_VALUATION_PER_REDUCTION_PATH  O_p(T)
S_RELATION_COMMON_BULK_AND_HOMOTOPY       PROVED
Z_CONSTANT_CONSUMER_FROM_LOCALIZATION    NEEDS LABELLED INTEGRAL DIAGRAM
S_LOCALIZATION_ALONE_IMPLIES_BIR_7        FALSE
```

The prototype `(2X-1)` has an exact integral consumer `Z/2^T Z`, so its
lost valuation is charged once with logarithmic cost `T log 2`.  For a
general prime, the same conclusion is conditional on compatibility of the
valuation labels with the adjacent common bulk, augmentation, and BIR-7
snake diagram.  IFA-3 remains separate.  For the actual nonzero Schanuel
relation prime it cannot be a tangent derivation on the quotient: the
full-axis tangency obstruction is proved in
`T4-ROY-ORBIT-DIFFERENTIAL-PRIME-AUDIT.md`.  The remaining target is an
ambient, non-tangent Roy comparison with explicit conormal-defect
cancellation.

## 2. Fixed localization theorem for the Rees ideal

Let `J_Q` be the `t`-saturated homogeneous Rees ideal of the rational
filtered quotient.  Choose a degree-compatible reduced homogeneous
Groebner basis and a finite graded Schreyer resolution over `Q[t,x]`.
There is one integer `D` which simultaneously clears:

1. coefficients and leading coefficients of the Groebner basis;
2. coefficients in the finite Schreyer differentials;
3. the finite mutual-containment identities comparing it with the chosen
   integral Rees generators, and the identities proving Buchberger and
   Schreyer reductions;
4. the finite homology generators of the cleared complex;
5. the `t`-torsion generators measuring failure of saturation after base
   change.

After enlarging `D`, all leading coefficients are units in `R=Z[1/D]`.
The normalized basis is monic over `R`.  The ordinary division proof then
gives a direct decomposition

```text
R[t,x] = J_R direct_sum R{standard monomials}.       (2.1)
```

Thus standard monomials give an explicit free `R`-basis in every graded
strand, simultaneously in all degrees.  This is stronger and more explicit
than invoking generic freeness strand by strand.

The same monic-reduction proof of Schreyer's theorem works over `R`: every
leading coefficient used in reduction is a unit, and the fixed finite
Schreyer complex becomes exact after the homology-torsion integers have been
included in `D`.  Likewise the `t`-torsion module is finitely generated; it
vanishes over `Q`, so inverting one further integer kills it and restores
`t`-saturation.  Therefore base change and saturation are valid after this
single fixed localization, not after a degree-dependent choice.

This proves the relation parts of S-IFA-1 and S-IFA-2.  It does not construct
the non-tangent ambient Roy comparison required by IFA-3.  Tangency of all
axis derivations on a nonzero actual relation prime is not merely unproved;
it is impossible by differential simplicity of the Laurent parameter ring.

Because the Groebner and all Schreyer bases are fixed and monic, deterministic
division of monomials and syzygy monomials gives strandwise splitting maps.
Recursing through the finite resolution produces one global graded
deformation retract

```text
d h+h d=id-i pi,        pi i=id,                    (2.2)
```

where `i` is the standard-monomial section and `pi(1)=1`.  This is a based
construction, not a choice of inverse to a growing matrix.

## 3. Quantitative reduction over `R`

Choose a positive integral comparison weight realizing all finitely many
leading-term inequalities in the Groebner and Schreyer bases.  It can be
chosen with a dominant total-degree component.  A homogeneous input of
degree at most `T` stays in that degree range, and every rewrite lowers the
comparison weight by at least one.  Hence each reduction path has length
`O_p(T)`.

If `v_q` is a valuation for `q|D`, every fixed rewrite coefficient has a
fixed lower valuation.  Along a path,

```text
-v_q(coefficient) <= C_(p,q) T+C_0.                 (3.1)
```

Branching can increase the number and archimedean numerator size of terms,
but it does not add denominators across parallel branches; common
denominators are controlled by the maximum path length.  Since the number
of possible monomials is polynomial in `T`, the emitted standard/reduction
matrices have

```text
log height = O_p(T+log r_T).                         (3.2)
```

This avoids the generic `O(r_T T)` HNF height from a global saturated basis.
It is a local rewrite bound, not a determinant bound.

The same estimate applies to the recursive maps in (2.2), since the
homological length is fixed and every Schreyer lift uses another decreasing
rewrite path.  Choose the original cleared integral lattices in the finite
free resolution.  For a common `E(T)=O_p(T)`, multiplying (2.2) clears every
`S`-denominator and gives on the relative relation factor

```text
d H_T+H_T d=D^E id.                                  (3.3)
```

On degree zero the corresponding identity retains the projection `i pi`,
which fixes the labelled constant.  Since the resolution, bases, and labels
are global and graded, adjacent cumulative windows have literally identical
lower strands.  Thus the *relation factors* of SL-4 and SL-5 are proved.
This does not identify them with the complete signed four-face endpoint.

## 4. Why localization alone loses BIR-7

Over `Z[1/q]`, multiplication by `q^M` is an isomorphism for every `M`.
The one-cell complexes `[q^M]` and `[1]` are therefore indistinguishable
after localization, although their integral cokernels are `Z/q^M Z` and
zero.  No functor applied only to the localized complex can recover `M`.

Likewise, `1` may be primitive in an `R`-basis but divisible by an arbitrarily
large `q`-power in the underlying bounded `Z`-window.  Consequently an
S-version of BIR must emit, for every `q|D`:

```text
lambda_q(cell),
the valuation of every labelled differential/augmentation arrow,
the adjacent identification of labels on the literal common bulk,
and the integral endpoint map to the same Z/a_N Z consumer.              (4.1)
```

The common bulk cancels only if its labels agree literally on both adjacent
sides.  Otherwise summing valuation changes over all bulk cells recreates a
rank-sized determinant.  On the exceptional endpoint, a controlled integral
identity

```text
d h+h d=D^E id,       E=O_p(T),                      (4.2)
```

must be compatible with the augmentation and primitive constant label.
Then the same snake diagram as BIR-7 shows that the `S`-primary part of the
cyclic obstruction is killed by `D^E`; it is charged once.  Equation (4.2),
not mere exactness over `R`, is the required descent datum.

For the product formula, the identical ledger bounds all negative
`q`-valuations by `E v_q(D)`.  Scaling the rank-one certificate once by
`D^E` makes it integral and costs `E log D=O_p(T)`.  Scaling each ambient
basis vector independently and multiplying their indices would be invalid.

## 5. Complete prototype: `p=(2X-1)`

Homogenize the ordinary degree relation:

```text
g=2X-t.
```

Over `R=Z[1/2]`, it is monic as `X-t/2`; the degree-`T` quotient has the
single standard monomial `t^T`, and the augmentation fixes it as the
constant label.

In the integral degree-`T` monomial basis

```text
e_k=t^(T-k) X^k,       0<=k<=T,
```

the relation matrix has columns

```text
d_k=2e_(k+1)-e_k.                                    (5.1)
```

All nonzero Smith factors of `d` are one.  Appending `e_T` gives a unimodular
square matrix, so the integral quotient itself is free on `[e_T]`.  The
cleared evaluation is

```text
[2^T,2^(T-1),...,2,1],                               (5.2)
```

and annihilates every column in (5.1).

The labelled constant is `e_0=t^T`.  In the free quotient,

```text
[e_0]=2^T[e_T].                                      (5.3)
```

Equivalently, appending `e_0` rather than `e_T` to the relation matrix has
Smith form

```text
diag(1,...,1,2^T).
```

Thus the exact constant endpoint is

```text
0 -> Z[e_0] -> H_0(d)=Z[e_T] -> Z/2^T Z -> 0.        (5.4)
```

Over `R` the last group vanishes and `e_0` is primitive; the valuation ledger
remembers `v_2= T`.  Adjacent windows add exactly one `Z/2Z` layer, so the
entire loss is one exponent `2^T`, not the product of column rescalings
`2^(0+1+...+T)`.  The rational evaluation row
`[1,1/2,...,1/2^T]` becomes (5.2) after one common multiplication by `2^T`.

This is a complete prototype of the labelled BIR-7 consumer with
`a_T=2^T`: it uses the same constant label, the same relation matrix, and the
same cyclic endpoint.

## 6. General acceptance conditions

The `S`-lattice replacement is valid for the arbitrary-prime program only
after the following are emitted from one construction:

```text
SL-1  one fixed D and one monic t-saturated Rees/Schreyer complex over R;
SL-2  standard-monomial bases and O(T) reduction valuation bounds;
SL-3  an ambient labelled Roy shift plus explicit cancellation of the
      conormal non-tangency blocks in those same labels;
SL-4  identical labels on the adjacent common bulk;
SL-5  integral controlled homotopy (4.2) fixing the constant augmentation;
SL-6  the actual snake map from its endpoint to Z/a_N Z.
```

`SL-1--SL-2` are supplied by the fixed localization theorem above.
The relation-factor portions of `SL-4--SL-5` follow from the single global
graded retract (2.2)--(3.3).  The quotient-tangent interpretation of `SL-3`
is impossible for a nonzero actual Schanuel relation prime; its corrected
ambient non-tangent comparison remains open.  The extension of `SL-4--SL-5` to the complete signed
Roy/four-face object, and the actual cyclic snake map `SL-6`, are not
consequences of generic freeness or rational Schreyer exactness and remain
to be constructed.

Therefore finite localization repairs the non-finite `Z[1/2]` saturation
obstruction and gives the right rank-free cost model.  It does not, by
itself, finish arbitrary-prime BIR applicability.

## 7. Exact checker

`computations/t4_ifa_s_localized_constant_ledger.py` verifies for
`0<=T<=12`:

- (5.1) has only unit Smith factors;
- adjoining `e_T` is unimodular;
- adjoining the labelled constant `e_0` has final Smith factor `2^T`;
- the rational and cleared evaluation rows annihilate the relation matrix;
- adjacent endpoint exponents differ by exactly one factor `2`;
- localization without a valuation label forgets arbitrary powers `2^M`.
