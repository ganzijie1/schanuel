# Fixed-packet literal repair: determinant line and CommonRoy interface

Date: 2026-11-26

## 1. Verdict

Put `C_f,q=96 S_f,q` for the all-`q` literal attachment proved in
`T4-TRANSLATED-DEFECT-FOUR-FACE-AUDIT.md`, with `f=B,R`.  This is an honest
map of integral based lattices.  Its determinant-line and Euclidean data can
be computed on that same object.  It is not, however, the current T2 terminal
four-bundle or its endpoint consumer.

The obstruction is an object-key mismatch, not a missing scalar normalization:

```text
T4: (f,q, old+literal-added production labels, C_f,q, standard based metric),
T2: (fixed F, V_2^* wedge V_3^*, C_1(e) tensor C_3(e), weighted falling metric).
```

The T4 domain rank is `2q`; the T2 ordinary terminal bundle has rank four.
They agree only accidentally at `q=2`.  The T4 attachment contains neither a
chosen primitive constant target nor the T2 terminal covector/evaluation
consumer.  No based maps `S,T`, constant augmentation, or pullback identity
`G_pull=S^T G_T2 S` has been supplied.  Thus this fixed repair cannot be fed
to the existing T2 consumer as the same object.

## 2. Exact Euclidean Gram

In cell order the rational attachment Gram `G_f,q=S_f,q^T S_f,q` is the
`2x2` block tridiagonal Toeplitz matrix

```text
G_f,q=Toeplitz_tridiagonal(A_f,B_f,B_f^T),

A_B=[57151/1152  15845/768]   B_B=[-127/16  -185/96]
    [15845/768    7095/512]       [ 919/192  225/128],

A_R=[2233/8   2659/16]        B_R=[-401/8    -26]
    [2659/16    221/2]            [ -11/2  -29/8].                 (2.1)
```

This is an all-`q` identity: it follows from the two Toeplitz diagonals of
`S_f,q`, not from fitting determinants.  The integral Gram is
`C_f,q^T C_f,q=96^2 G_f,q`.  Hence the Euclidean determinant-line norm is
exactly `96^(2q) sqrt(det G_f,q)`.

The minimum-norm left inverse has norm `1/sigma_min(C_f,q)`.  It has exact
growth `Theta(1)`.  For B, every cell contains independent rows

```text
K_B=[4 -6;-10 -9],
K_B^T K_B=[116 66;66 117],
lambda_min=(233-5 sqrt(697))/2.                       (2.2)
```

For R, after extracting the common factor 24, every cell contains the five
independent rows

```text
K_R=[14 11;-20 -16;6 5;-12 -8;3 2],
K_R^T K_R=[785 606;606 470],
lambda_min=(1255-3 sqrt(174241))/2.                  (2.3)
```

These disjoint per-cell rows give q-independent positive lower bounds for
`sigma_min`.  The exact row/column `l1` bounds already proved give uniform
upper bounds for `sigma_max`, so the reciprocal singular value is bounded
above and below by positive constants independent of `q`.  There is no
Hilbert-rank loss in this fixed packet.

## 3. Exterior content and Smith data

On the unified denominator-96 lattice, exact Smith computation gives

```text
face B:  SNF(C_B,q)=diag(1^q,48^q),   exterior content=48^q,
face R:  SNF(C_R,q)=diag(24^(2q)),     exterior content=24^(2q).    (3.1)
```

The checker currently verifies (3.1) exactly for `q=1,...,4`.  The R pattern
also has an immediate all-`q` splitting proof: `C_R,q/24` contains the
disjoint per-cell blocks (2.3), whose maximal minors have gcd one.  The B
all-`q` Smith formula still requires an explicit integral Toeplitz Smith
reduction; it is therefore recorded as a regression pattern rather than used
as a theorem.  In particular, neither face is primitive after denominator
clearance in its top exterior degree.  This finite content is attachment
content, not a CommonRoy constant-line image ideal.

## 4. Same-object failure certificate

The existing T2 consumer requires a stabilized endpoint map `D`, a primitive
constant `E_T2`, an augmented map `[D|-E_T2]`, evaluation preservation, and
the weighted coefficient/falling Gram.  The repaired T4 object supplies only
the relation attachment `C_f,q` into its literal production-label lattice.
Consequently:

```text
ambient based lattice:       different,
rank:                        2q versus 4 (or 45 after colour closure),
distinguished constant:      absent on C_f,q,
consumer class:              absent,
metric:                      standard literal-label versus weighted falling,
based intertwining maps:     absent.
```

Smith content and bounded Euclidean inverse do not repair any of these type
errors.  The fixed-packet mapping cone is therefore a valid finite-place
supplier, but not yet a `CommonRoyCertificate` or a T2 endpoint object.

## 5. Checker

Run `python computations/t4_literal_common_roy_interface.py`.  It reconstructs
the exact Gram blocks from the labelled local templates, checks the Toeplitz
identity and Smith regressions, verifies the coercive row blocks, and emits
`same_object_identification=False`.
