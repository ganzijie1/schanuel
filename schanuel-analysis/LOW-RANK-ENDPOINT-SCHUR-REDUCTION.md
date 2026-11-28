# Low-rank endpoint Schur reduction

Date: 2026-11-25

## 1. Rectangular right-inverse identity

Let `X,Y,Z` be finite-dimensional vector spaces over a field.  Suppose

```text
A_0:X->Y,       R_0:Y->X,       A_0 R_0=I_Y,
U:Z->Y,         V:X->Z.
```

Put `A=A_0+UV` and

```text
S=I_Z+V R_0 U.                                      (1)
```

If `S` is invertible, then `A` has the right inverse

```text
R=R_0-R_0 U S^(-1)V R_0.                            (2)
```

Indeed,

```text
A R
 =(I_Y+UVR_0)(I_Y-U S^(-1)V R_0)
 =I_Y+U[I_Z-S^(-1)-(V R_0 U)S^(-1)]V R_0
 =I_Y.
```

Thus a rank-`r` endpoint perturbation of a rectangular surjection is governed
by an `r x r` Schur matrix, independently of the ambient dimensions.

### Cokernel-relative saddle identity

The following version does not assume that `A_0` is onto.  Put
`Y_0=im A_0`, choose a projection `P:Y->Y_0`, let `pi=I-P` denote the
quotient coordinate, and choose `R_0:Y_0->X` with `A_0R_0=I_(Y_0)`.
Write `K=ker A_0` and `V_K=V|K`.  Then `Ax=y` is solvable if and only if
there are `z in Z` and `k in K` satisfying

```text
pi U z = pi y,                                        (2a)
(I_Z+V R_0 P U)z-V_K k = V R_0 P y.                  (2b)
```

Given a solution, one recovers

```text
x=R_0 P(y-Uz)+k.                                     (2c)
```

To prove the equivalence, start with `Ax=y`, set `z=Vx`, and note that
`A_0x=y-Uz` is in `Y_0`, which gives (2a).  Then
`x-R_0P(y-Uz)` lies in `K`; applying `V` gives (2b).  Conversely,
(2a) makes `y-Uz` an element of `Y_0`; equations (2b)--(2c) give `Vx=z`,
and hence `Ax=A_0x+Uz=y`.

Thus for a selected target subspace `T subset Y`, exact solvability is the
image-containment problem for the saddle operator

```text
(z,k) |-> (pi U z, (I+V R_0 P U)z-V_K k)             (2d)
```

on the corresponding right-hand sides
`(pi y,V R_0 P y)`, `y in T`.  This is the precise relative replacement for
the invalid assumption that the bulk map already has a right inverse on all
constant targets.

## 2. Metric and integral ledgers

For compatible operator norms, (2) gives

```text
||R|| <= ||R_0||
 +||R_0 U|| ||S^(-1)|| ||V R_0||.                   (3)
```

Consequently all new archimedean loss beyond the bulk inverse is localized
in `S^(-1)` and in the two endpoint maps.  When the data are integral after
fixed denominator clearing, the finite-place anomaly is likewise localized:
the denominator and primitive-content loss of the correction is controlled
by the Smith data of `S` together with those fixed endpoint denominators.
This statement does not assert that `det S` is a unit; it identifies the only
new finite matrix whose saturation must be proved.

## 3. Application to the selector problem

`FINITE-JET-TRANSLATION-BOUNDARY-LEMMA.md` proves

```text
Tau_a^(-1)L Tau_a=L-aI+u_a e_A^T,
rank(Tau_a^(-1)L^s Tau_a-(L-aI)^s)<=s,
```

with the degree-`s` difference factoring through the top `s` input jets.
After collecting all finite-horizon coefficients, the full selector therefore
has the schematic form

```text
A_full=A_bulk+U_endpoint V_endpoint.                 (4)
```

The second factor in (4) reads only the top endpoint bands.  However, the
exact conjugated bulk contains the moving operator `L-J`, not the pure graded
operator `L`.  Exact checks at `(A,B,q)=(3,1,1),(3,2,1),(4,1,2)` show that
`im A_bulk` does not contain every constant target although `im A_full` does.
Therefore the right-inverse theorem of Section 1 cannot be applied directly
with the constant-target space as `Y`; no such bulk right inverse exists.

The correct reduction is cokernel-relative.  Put

```text
Y_0=im A_bulk,       H=Y/Y_0,       pi_H:Y->H.         (4a)
```

The endpoint variables must first solve the finite compatibility equation

```text
pi_H U_endpoint z=pi_H(target).                        (4b)
```

Only after choosing such a lift may the remaining component in `Y_0` be
solved by a bulk right inverse and reduced to a Schur equation on the kernel
of `pi_H U_endpoint`.  This is a Feshbach/saddle-point reduction, not the
ordinary Woodbury formula alone.  The associated-graded Pade theorem controls
the principal compatibility map, but the exact relative spaces and endpoint
bases still have to be assembled.

Once that cokernel-relative decomposition is identified, the three remaining
gates become three properties of the same endpoint compatibility/Schur
complex:

```text
T1: the compatibility map is onto and the residual Schur map is invertible;
T2: their right inverses have log norm O(A log A+A log(B+1));
T3: their primitive Smith loss divides A!(B!)^2
    after the flat endpoint factors are removed.      (5)
```

The rank-one translation anomaly already has weighted norm at most
`(B+1)2^(A+1)`, so the individual endpoint maps satisfy the Roy height
budget.  The nontrivial work is to prove cancellation and saturation in `S`,
not to re-estimate the ambient selector matrix.

## 4. Methodological role

This is the finite-dimensional analogue of a relative homological
perturbation argument with a low-rank boundary.  It separates four ledgers that were
previously entangled:

1. bulk exactness (graded Pade);
2. endpoint extension (Schur invertibility);
3. archimedean conditioning (norm of the same inverse);
4. finite saturation (Smith data of the same matrix).

The ordinary rectangular identity in Sections 1--2 is a proved linear-algebra
tool.  Its direct bulk-surjective application to the selector is disproved;
the relative Feshbach formulation (4a)--(4b), including explicit quotient and
endpoint bases, remains to be proved for the full finite-horizon selector.  No Schanuel conclusion is
claimed until that assembly and all three bounds in (5) are proved.
