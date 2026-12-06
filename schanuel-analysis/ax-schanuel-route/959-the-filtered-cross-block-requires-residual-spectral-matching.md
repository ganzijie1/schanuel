# The filtered cross-block requires residual spectral matching

Status: THEOREM for the local splitting criterion; BARRIER to coupling a
purely nonunit Katz quotient to a residual-unit source block.

Notes 956--957 put a flag-preserving relative map in the form

    M = [ C  0 ; D  E ].                              (1.1)

A nonzero matrix `D` does not by itself define a nonsplit extension.  This
note gives the exact invariant and a necessary condition for the desired
`p=7` coupling.

## 1. Change of splitting

For an arbitrary lower unipotent flag-preserving change of splitting

    L_X = [ I 0 ; X I ],

direct multiplication gives

    L_X^(-1) M L_X
      = [ C 0 ; D+E X-X C  E ].                       (1.2)

Consequently the invariant cross-class is

    [D] in coker(delta_(E,C)),
    delta_(E,C)(X)=E X-X C.                           (1.3)

The block is split over a ring `R` exactly when the Sylvester equation

    E X-X C=-D                                        (1.4)

has a solution over `R`.

## 2. Residually disjoint spectra force splitting

Let `R` be a complete DVR with residue field `k`.  If the characteristic
polynomials of `bar(E)` and `bar(C)` are coprime in `k[X]`, the residual
Sylvester operator

    bar(delta): Mat -> Mat

is invertible.  This is the standard Sylvester resultant criterion: its
determinant is, up to sign, the resultant of the two characteristic
polynomials.  Hence `det(delta)` is a unit of `R`, so (1.4) has a unique
integral solution for every `D`.  Every such cross-block is locally split.

In particular, if

    C = c I with c in R^times,
    bar(E) is nilpotent,

then `bar(E)-bar(c)I` is invertible and every `D` splits.  A unit source
block therefore cannot carry a purely positive-valuation Katz quotient by
means of (1.1).

## 3. The scalar model and the old Yoneda transmitter

For scalar blocks `C=(c)` and `E=(e)`, (1.3) is simply

    [D] in R/(e-c).                                   (3.1)

Thus a unit `D` is nonsplit precisely when `e-c` is a nonunit.  The local
transmitter already isolated in Notes 811 and 911,

    [ 7^a  1 ; 0  mu ]

(up to reversing the filtration convention), satisfies the required
condition when `mu` is also divisible by 7: both diagonal blocks have
residual eigenvalue zero and the unit cross-entry survives modulo their
difference.  This explains why that model is nonsplit, while the tempting
choice `C=I`, `E=7^a I` is split over `Z_7`.

## 4. Revised Katz--Pade interface

Let `E_n` be a complete Katz--Bockstein quotient block with determinant
depth `k_n`.  To make its positive-valuation elementary divisors contribute
to the cross-class, the source block `C_n` must contain a residual generalized
eigenspace with the same eigenvalue, and `D_n` must have nonzero projection
to the corresponding Sylvester cokernel.  Equivalently, the following three
conditions are jointly necessary:

1. `E_n` has the depth `k_n` of Note 955;
2. `C_n` is residually spectrally matched to the nonunit part of `E_n`;
3. the matched component of `D_n` is not in `E_n X-X C_n`.

The exact determinant theorem in Note 958 still ensures that all `s` complex
Pade remainder rows survive.  What changes is the finite-place design: the
Katz block cannot be inserted only on the quotient side with a unit source
action.  A matched two-sided Bockstein block, analogous to the cyclic
transmitter, is required.

The checker `tools/check_filtered_sylvester_cross_class.py` verifies (1.2),
the scalar quotient, and split/nonsplit examples over `Z/7^m Z`.
