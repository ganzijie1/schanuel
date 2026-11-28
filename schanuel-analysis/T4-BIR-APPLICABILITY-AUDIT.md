# T4/BIR applicability audit for an arbitrary fixed relation prime

## 1. Scope

This audit separates three logically different statements:

1. the conditional cancellation theorem under BIR-1--BIR-7;
2. checked coordinate, principal, Hilbert--Burch, and regular-sequence
   prototypes;
3. construction of BIR-1--BIR-7 for the actual Roy orbit--jet/Rees window of
   every fixed relation prime.

Only (3) can justify the phrase "T4 finite place is closed for every fixed
relation model."  The current corpus proves (1), contains nontrivial evidence
for (2), but does not yet prove (3).

## 2. Itemwise evidence matrix

| Interface | Actual requirement | Current evidence | Status |
|---|---|---|---|
| BIR-1 | A controlled saturated target lattice with primitive constant in the actual finite window | `R_N^sat` is defined intrinsically and evaluation descends to it; no uniform explicit based construction or height control for an arbitrary fixed prime is displayed | PARTIAL |
| BIR-2 | A signed based finite free resolution exact over `Z` after truncation | Exact integral complexes are checked for special prototypes; generic freeness and a rational resolution do not supply integral exactness for every fixed prime | OPEN |
| BIR-3 | Strict Roy/Rees filtration and forward-closed finite window | Conditional Rees criteria and four-face support are proved; the criteria are not verified for every arbitrary fixed prime and actual adjacent window | OPEN |
| BIR-4 | Lower-filtered Spencer/Roy chain lift plus the same evaluation augmentation | Evaluation descent is formal once the resolution and lift exist; raw endpoint evaluation is checked, but the arbitrary-prime recursive lift and its coefficient bound are not constructed | PARTIAL |
| BIR-5 | Literally identical based integral bulk with primitive inclusions | The `Cone(id)` cancellation theorem is correct conditionally, and the master audit asserts the desired bulk; an explicit arbitrary-prime based construction proving exactness and primitivity is absent | OPEN |
| BIR-6 | The actual relation endpoint has a length-`L_p` Bockstein filtration killed one step at a time by `D_p` | The abstract exponent lemma is proved and support/length heuristics are available; the filtered group has not been identified with the actual certificate endpoint for every fixed prime | PARTIAL |
| BIR-7 | Exact map from that endpoint obstruction to the same cyclic constant-line quotient `Z/a_N Z` | Prototype consumers are checked; no general arbitrary-prime consumer sequence is displayed | OPEN |

Canonical verdict:

```text
BIR_CONDITIONAL_THEOREM=PROVED
BIR_PROTOTYPE_COVERAGE=PARTIAL
BIR_ARBITRARY_FIXED_PRIME_APPLICABILITY=OPEN
T4_ARBITRARY_FIXED_PRIME_FINITE_PLACE=OPEN
```

The explicit obstruction and constructive reduction are in
`T4-BIR-GENERAL-CONSTRUCTION-OBSTRUCTION.md`.  In particular, the principal
prime `(Y-2X^2)` has torsion-free domain quotient `Z[X]`, but its raw
degree-one window has index `2` in its saturation and its associated graded
has `Z/2Z` torsion.  This blocks automatic BIR-2 surjectivity and any
primitive/flat-Rees shortcut.  A separate exact filtered-complex example in
the same audit shows that total exactness does not imply BIR-3 strictness;
the BIR-5 identification likewise still requires the actual adjacent
subcomplexes.  The exact checker is
`computations/t4_bir_general_obstruction_check.py`.

## 3. Why the previous master claim was too strong

Finite generation and generic freeness can place all bad integral behavior on
finitely many primes and provide a structural annihilator.  They do not by
themselves provide:

- a strict integral truncation of a chosen resolution;
- primitive inclusions into two adjacent finite windows;
- a literally common based quotient;
- the chain lift through all lower filtered terms;
- or the consumer map from the resulting obstruction to `Z/a_N Z`.

Consequently, an annihilator for an ambient filtered homology group cannot be
substituted for BIR-7.  The exponent theorem `D_p^L_p T_rel=0` becomes a bound
on `a_N` only after the exact consumer sequence is constructed.

## 4. Refined route: controlled isogeny rather than integral splitting

After common based stabilization and cancellation, the endpoint comparison
has the block form

```text
D_N = [[P_N,C_N],[0,R_N]].
```

An integral unitriangular splitting would require

```text
C_N=P_N X_N+Y_N R_N,
```

which is false in general even when the diagonal blocks have matching Smith
data.  The weaker and sufficient target is a controlled isogeny

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin.
```

The associated rational shear fixes the primitive constant coordinate.  It
is used only to compare real affine solution sets; the positive generator
`a_N` remains the generator of the original integral endpoint and is already
charged through `a_N | D_fin`.  Hence the denominator is not charged a second
time through an ambient-rank determinant.

If the recursive extension operator strictly lowers a filtration of depth
`O_p(A)` and has polynomial local coefficients, finite Neumann inversion gives

```text
log cond(U_N)=O_p(A log(A+B+2))=o(N^u).
```

This reduces the T2--T4 bridge to two concrete suppliers:

1. prove that `D_fin` annihilates the actual extension class represented by
   `C_N`, not merely an unrelated endpoint group;
2. prove a polynomial bound for the local recursive lift coefficients.

These are also the missing data needed to upgrade BIR-6/BIR-7 from an abstract
endpoint theorem to the actual CommonRoyCertificate.

## 5. Methodological asset

The reusable paradigm is:

```text
integral invariant first
  -> rational controlled isogeny fixing the distinguished line
  -> compare affine minimum norms
  -> charge the finite denominator only in the original cyclic invariant
  -> charge archimedean distortion only through the shear condition number.
```

This is stronger and more portable than demanding integral splitting.  Its
failure boundary is equally important: a controlled annihilator is useful
only when it kills the same extension class and the same cyclic consumer used
by the final product-formula argument.
