# Khovanskii Hasse residue: exact branch selection and no-gain audit

Date: 2026-11-29

## 0. Verdict

The invariant Hasse construction does give an exact algebraic selector for
the exponential leaf through a certified relation point.  It does not, by
itself, give the missing relation-conditioned degree drop.

Let

```text
R=Q[X_1,...,X_ell,Y_1^+-,...,Y_ell^+-],
A=R/q,
D_j=partial_Xj+Y_j partial_Yj,
```

where `q` is the relation prime of a hypothetical essential Schanuel
counterexample.  For a Khovanskii certificate `F_1,...,F_ell in q`, put

```text
M=(D_j F_i mod q),                 J=det M != 0 in A,
G_i(H)=sum_(alpha!=0) D^alpha F_i H^alpha/alpha! in A_J[[H]].
```

Then `H -> G(H)` is a formal coordinate automorphism.  Consequently

```text
A_J[[H]]/(G_1,...,G_ell) = A_J
```

canonically, and every quotient trace, norm, or Grothendieck-residue selector
returns the constant term `phi(0)`.  Applied to a Roy section, this is exactly
its restriction to the original relation point.  The certificate has selected
the correct formal branch, but it has not compressed dimension, lowered
height, or turned the selected complex value into an algebraic integer.

```text
FORMAL EXPONENTIAL BRANCH SELECTOR:                    CONSTRUCTED
FORMAL QUOTIENT RANK OVER A_J:                         ONE
QUOTIENT TRACE/NORM OF phi:                            phi(0)
NEW RELATION-CONDITIONED HEIGHT OR DEGREE GAIN:         FALSE
FINITE TRUNCATION KOSZUL-ACYCLIC:                      FALSE
NONTRIVIAL INFORMATION CAN REMAIN IN:                  HALO OR q/(F)
SCHANUEL PROVED:                                       FALSE
```

## 1. Formal coordinate theorem

Because every `F_i` belongs to `q`, its Hasse flow has zero constant term
modulo `q`.  Its linear term is

```text
G_i(H)=sum_j (D_jF_i mod q) H_j + O((H)^2).
```

After localizing at `J`, the formal inverse function theorem gives a unique
inverse `H=Lambda(G)` with zero constant term.  This is an algebraic formal
power-series construction over `A_J`; no analytic inverse theorem and no
choice of complex embedding is being used.

The automorphism sends the ideal `(H_1,...,H_ell)` to
`(G_1,...,G_ell)`.  Therefore evaluation at the unique formal intersection
is the based isomorphism

```text
B/(G) -> A_J,                  [phi(H)] |-> phi(0),
B=A_J[[H]].
```

This is the precise positive content of Khovanskii transversality for the
formal exponential leaf.

## 2. Trace, norm and residue do not create a new endpoint

The quotient `B/(G)` is finite free of rank one over `A_J`.  Hence

```text
Tr_(B/(G)/A_J)(phi)=phi(0),
Nm_(B/(G)/A_J)(phi)=phi(0).
```

Equivalently, after the standard Jacobian normalization, the local residue
of `phi dH_1...dH_ell/(G_1...G_ell)` equals `phi(0)`.  Thus a proposed
`Khovanskii norm`, `Khovanskii trace`, or `Hasse resultant` formed only from
this rank-one local algebra is not the new `Delta_N` required by
`RelationConditionedExponentialExcessDegree`; it is the old value written in
formal coordinates.

This conclusion is invariant under changing the certificate generators.
The Jacobian factors introduced by the coordinate change are precisely the
factors cancelled by the complete Koszul determinant.  Their cancellation is
necessary for coordinate invariance, but it also shows that no unexplained
positive degree remains in the completed local object.

## 3. Exact finite-window halo

The truncated ring

```text
B_T=A_J[H_1,...,H_ell]/(H)^(T+1)
```

still has `B_T/(G)=A_J`, because the formal inverse truncates.  However the
sequence `G_1,...,G_ell` is not regular in the Artinian ring `B_T`: every
positive-degree element is a zero divisor near the top boundary.  Thus its
Koszul complex is not a resolution.

For `ell=2`, a coordinate change reduces the calculation to `(H_1,H_2)`.
Writing `K_T` for its Koszul complex, exact linear algebra gives

```text
dim H_0(K_T)=1,
dim H_1(K_T)=T+2,
dim H_2(K_T)=T+1.
```

The top homology is the degree-`T` socle.  The equality

```text
1-(T+2)+(T+1)=0
```

is the finite Euler cancellation; it is not acyclicity.  Any claimed finite
window determinant comparison which deletes `H_1,H_2` without an explicit
collar map loses this halo.

## 4. Consequence for the active route

The completed Khovanskii regular sequence has now been exhausted as a source
of arithmetic gain.  A successful relation-conditioned endpoint must retain
information not present in the rank-one formal quotient.  There are only two
typed locations in the current construction:

1. the relative boundary homology of `B_(T+s)->B_T`, coupled nontrivially to
   the selected Roy derivative and literal `A_fin` packet; or
2. extra relation data in the conormal/syzygy quotient represented
   schematically by `q/(F_1,...,F_ell)`, including the fact that
   `dim V_x<ell` whereas the certificate has only `ell` leaf equations.

The first option is the exact target of
`WindowStableKhovanskiiHasseKoszulLift`.  The second requires a global
relation-complex or elimination construction.  Merely completing the local
ring, taking its trace/norm, or invoking determinant-of-cohomology cannot
substitute for either one.

This also supplies a falsification test for future proposals: if the proposed
`relation_map` remains unchanged after replacing `(q,F)` by the formal
coordinate ideal `(H_1,...,H_ell)`, then it is a branch selector but not a
relation-conditioned degree-drop mechanism.

## 5. Two-logarithm check

For the depth-one certificate

```text
F_1=Y_1-2,                  F_2=Y_2-3,
```

the invariant flow gives

```text
G_1=2(exp(H_1)-1),          G_2=3(exp(H_2)-1).
```

The inverse is

```text
H_1=log(1+G_1/2),           H_2=log(1+G_2/3).
```

Modulo any total-degree cutoff this is a polynomial coordinate
automorphism.  Setting `G_1=G_2=0` returns `H_1=H_2=0`, and the checker also
verifies the finite Koszul homology dimensions above for cutoffs `1` through
`6`.

## 6. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_khovanskii_hasse_residue_no_gain.py
```

The check uses exact rational symbolic arithmetic and exact matrix ranks.
