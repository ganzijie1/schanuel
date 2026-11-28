# Filtered orbit to repeated actual-T2-line attachment

Date: 2026-11-28

## 0. Verdict

The high-precision derivative orbit has an exact weighted endpoint after
passing to its natural two-step filtered grade.  This endpoint is stronger
than a rank statement and weaker than a chain map from the complete ambient
T4 complex.

Let

```text
O=(P,DP,...,D^(2r-1)P)
```

and order the abstract orbit basis as the clean half
`D^rP,...,D^(2r-1)P` followed by the deep half `P,...,D^(r-1)P`.
The clean adjacent-jet block `A_cl` and the cleared high-precision Hasse
boundary block `B_hp` are both integral and nonsingular.  On the filtered
grade the literal observation matrix is

```text
C_gr=diag(A_cl,B_hp).                                (0.1)
```

For every integral full-rank matrix `C`, not only for a Hasse translation,
the repeated actual T2 exterior-line construction gives integral maps

```text
S_C(z_j)=3 sum_k C[k,j] ad_k,
T_C(z_j)=  sum_k C[k,j] p_*,k,
D=direct_sum L_*^sat,       M=3I,
D S_C=T_C M.                                         (0.2)
```

Here `p_*` is the actual primitive `B=5` post-defect exterior line and each
summand carries the transported seven-layer weighted Gram.  Therefore

```text
T_C^t G_T2 T_C=q_* C^t C.                            (0.3)
```

For (0.1), the clean/deep cross block is zero and the projected deep Gram is

```text
Q_deep=q_* B_hp^t B_hp,
det Q_deep=q_*^r det(B_hp)^2.                        (0.4)
```

The actual bottom exterior return is `delta_* C`, so no scalar fold erases
the determinant.

```text
FILTERED CLEAN/DEEP GRADE MATRIX:                    CONSTRUCTED
GRADE MATRIX INTEGRAL AND FULL RANK:                 PROVED
REPEATED ACTUAL T2 LINE CHAIN MAP:                   PROVED
FILTERED WEIGHTED GRAM:                              q_* C_gr^t C_gr
PROJECTED DEEP GRAM:                                 q_* B_hp^t B_hp
ACTUAL BOTTOM RETURN:                                delta_* C_gr
ORBIT-TO-SATURATED-ORBIT SMITH INDEX:                EXPLICIT
ORBIT INDEX HEIGHT AT ACTIVE SCALE:                  SUBCRITICAL
AMBIENT T4 FOUR-FACE DESCENT:                        OPEN
ROY ANALYTIC NORM TO FILTERED T2 NORM:               OPEN
SCHANUEL PROVED:                                     FALSE
```

## 1. Why the filtered grade is the correct source

The first `r` orbit vectors lie in the deep filtration
`Lambda_(T+r)`.  The last `r` vectors map isomorphically to the clean
adjacent quotient.  The high-precision tail functional is intrinsically
defined on the deep subspace after division by `X^r`; extending it to the
whole ambient coefficient lattice requires a splitting.  Thus the honest
canonical map is (0.1) on the associated grade, not an unrecorded extension
of the boundary functional to all coefficient columns.

This distinction also explains why the complete `2r` Hasse translation
matrix from the shared-halo return and the paired derivative-orbit matrix
are not literally the same matrix.  The former changes coefficient and
Hasse coordinates on `Poly_(<2r)`; the latter observes two different
filtered pieces.  The repeated-line construction accepts either matrix,
but their determinant owners must not be identified.

## 2. Actual weighted T2 attachment

Let `L_*^sat:Gamma^2(Mat_2 Z)->Lambda^2 Z^10` and `p_*` be the actual
`B=5` saturated packet.  In its split source basis the active line has Gram
`q_*>0`, with the nine transverse directions completed by the identity.
Taking `2r` orthogonal direct-sum copies and using (0.2) gives the literal
integral commuting square.

Direct-sum orthogonality proves (0.3).  For (0.1), both the source and target
pullbacks are block diagonal.  Hence Schur reduction is exact and gives
(0.4), including every cross term rather than inferring them from marginal
norms.  The bottom restriction is

```text
delta_* C_gr,
det(delta_* C_gr)=delta_*^(2r) det(A_cl)det(B_hp).   (2.1)
```

The selected-prime unit property of `det B_hp` is therefore retained on an
actual weighted determinant line.

## 3. From the abstract orbit basis to the coefficient lattice

Let `J_orb` be the coefficient matrix whose columns are the reordered orbit
vectors.  It is injective.  Its image need not be saturated; exact samples
have nontrivial Smith factors.  Put

```text
Delta_orb=product of the 2r nonzero Smith factors of J_orb.
```

This is the precise finite isogeny between the abstract orbit lattice and
its saturation in the ambient coefficient lattice.  Hadamard and

```text
H(D^hP)<=(A+B)^h H(P)
```

give

```text
log Delta_orb
 <=O(r log H(P)+r^2 log(A+B)+r log((A+1)(B+1))).     (3.1)
```

On the active schedule `log H(P)<=N^(1+o(1))` and
`r=N^(3/5+o(1))`, so (3.1) has exponent at most `8/5`, below the
`39/20` determinant-gain exponent.  The orbit is therefore connected to
the saturated coefficient lattice by a controlled subcritical isogeny.
This does not by itself extend the grade functional to the full ambient T4
complex.

## 4. Exact remaining interfaces

Two comparisons remain and must not be merged.

1. `AmbientT4FilteredGradeDescent`: construct compatible maps in every
   relation/conormal/four-face degree whose restriction to the selected
   orbit is (0.1), or prove that the final determinant consumer needs only
   the selected filtered subcomplex.
2. `RoyAnalyticToFilteredRepeatedLine`: identify the norm in which Roy
   smallness supplies the Archimedean determinant gain with (0.3), or emit
   one adelic determinant record for their ratio.

The first is an algebraic chain-descent problem.  The second is the remaining
same-object analytic metric comparison.  Neither follows from paired rank,
Smith factors, or the existence of the positive repeated-line metric alone.

## 5. Reproduction

Run

```powershell
python computations/check_t4_filtered_orbit_repeated_t2_line_attachment.py
```

The checker constructs a nontrivial exact derivative-orbit packet, its
clean and cleared boundary blocks, the orbit Smith factors, and the actual
repeated `B=5` T2 chain.  It verifies (0.2)--(0.4) and the bottom return.
