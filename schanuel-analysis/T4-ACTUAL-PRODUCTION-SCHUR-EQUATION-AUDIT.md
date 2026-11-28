# T4 actual production Schur-equation audit

Date: 2026-11-26

## 1. Scope and verdict

This audit solves the two integral containment questions proposed in
`T4-JOINT-BR-TARGET-COLLAR-AND-SCHUR.md` for the displayed production map
on exact small windows:

```text
B=Y A,                 C=A Z.                         (1.1)
```

For an isolated increase of the target colour cutoff `B` or ordinary-jet
cutoff `R`, the production source does not change.  Thus the literal block
is `[A;B]`; `C,D` have zero columns and `C=AZ` is vacuous.  Four nonempty
blocks arise only after an additional, explicitly labelled synchronization:
`B/M` or `R/E`.  Those synchronized tests are diagnostics, not a redefinition
of target-only production growth.

The result is mixed and exact:

```text
actual q=2,M=2,E=3,R=B=1, B growth:  no rational Y;
actual q=2,M=2,E=3,R=B=1, R growth:  no rational Y;
synchronized B/M or R/E growth:      integral Z, no rational Y;
stable B or R recurrence:             integral Y after cutoff >=ME-1;
current joint asymptotic scaling:     never reaches that stable threshold.
```

Consequently the proposed Schur replacement does not close the actual
adjacent production endpoint or Gate I.  This is a theorem about the
two-term production matrix only.  It is not extrapolated to an undisplayed
signed four-face complex.

## 2. Literal adjacent blocks

Use the existing labels

```text
source x=(s,m,k),   0<=s<=q, 0<=m<M, 0<=k<E,
target y=(t,j,r),   0<=t<=q+R, 0<=j<=B, 0<=r<=R,
```

and

```text
Phi[y,x]
 =2^(mj) binom(r,t-s) m^(t-s)
    (k)_(r-t+s) j^(k-r+t-s).                         (2.1)
```

When only `B` or `R` grows, retain all old columns and partition the rows:

```text
Phi_new=[A;B].                                       (2.2)
```

For the optional synchronized experiments, add either the new mode `m=M`
or the new Euler order `k=E` and write

```text
Phi_new=[[A,C],[B,D]].                               (2.3)
```

All four blocks in (2.3) are literal submatrices of (2.1).  No zero padding
or abstract rank-equivalent replacement is used.

## 3. Actual finite endpoint: rational obstruction

At the same production window used by the actual constant-line endpoint,

```text
(q,M,E,R,B)=(2,2,3,1,1),
A: Z^18 -> Z^16,
rank_Q A=14.                                         (3.1)
```

For both adjacent target increases, exact rank gives

```text
direction       tail rows     rank A     rank [A;B]
B:1->2              8            14            18
R:1->2             14            14            18.  (3.2)
```

Hence in either direction

```text
row_Q(B) is not contained in row_Q(A),               (3.3)
```

so `B=YA` has no rational solution, a fortiori no integer solution.  The
nonzero Smith factors are

```text
SNF(A)       =(1^13,2),
SNF([A;B])   =(1^15,2,2,2)                           (3.4)
```

for both adjacent faces.  Thus the obstruction is new rational rank, not
merely a hidden denominator.

Under synchronized `B/M` growth, the block shapes are

```text
A 16x18, B 8x18, C 16x9, D 8x9,                     (3.5)
```

and under synchronized `R/E` growth they are

```text
A 16x18, B 14x18, C 16x6, D 14x6.                   (3.6)
```

Exact row-Hermite lifting gives an integral `Z` with `C=AZ` in both cases;
the canonical HNF-lift row norms are respectively `156` and `88`.  But
(3.3) is unchanged, so neither synchronized block admits the two-sided
Schur elimination.

### 3.1 Fixed-rank augmented defect decomposition

Although `B=YA` fails, the rational row-rank jump in (3.2) is exactly four
in both directions.  Choose four literal tail rows `E` whose classes form a
basis of the quotient by `row_Q(A)`.  Then every tail row has an exact
augmented decomposition

```text
B=Y A+W E.                                           (3.7)
```

The checker exhausts every four-row subset of the actual tail, rather than
accepting the first greedy complement.  For colour growth, 34 subsets are
admissible.  The best canonical rational decomposition, ordered first by
common denominator and then by row `l1` norm, uses

```text
(t,j,r)=(0,2,1),(1,2,1),(2,2,0),(3,2,1),
denominator 8,       row norm 12637/8.               (3.8)
```

For ordinary-jet growth, 64 subsets are admissible.  An integral augmented
decomposition exists, with the best selected labels

```text
(t,j,r)=(2,0,2),(2,1,2),(3,0,2),(3,1,2),
denominator 1,       row norm 1286.                  (3.9)
```

Thus the failed Schur equation can be replaced locally by a fixed
four-dimensional defect cell, but not for free.  The colour face retains a
2-primary denominator even after exhaustive optimization over literal
tail-row bases, whereas the jet face does not.  Equations (3.7)--(3.9) are a
candidate input to a signed four-face mapping cone; they do not prove that
the defect cells cancel on the other faces or that their heights remain
subcritical on the full production family.

The dimension four is not uniform in the production cutoff.  The all-`q`
theorem in `T4-ACTUAL-DEFECT-TRANSLATION-CELLS.md`, for the subfamily
`M=2,E=3,R=B=1`, proves

```text
rank A_q=4q+6,  dim ker A_q=2q,
rank defect_B=rank defect_R=2q.                      (3.10)
```

Two local source relations and their `s`-translates generate the full
kernel.  Literal colour and jet defect labels have quotient determinants
`24^q` and `(-4)^q`, while the local face comparison contains both 2- and
3-primary denominators.  Thus the scalable replacement for `B=YA` is a
width-two translated defect packet, not a globally fixed four-cell.  The
complete four-face differential must cancel or charge these translated
cells without paying their denominators independently at every `s`.

## 4. Minimum denominators after rational saturation

Rational solvability can occur on more saturated windows.  At

```text
(q,M,E,R,B)=(1,3,3,1,3),
A is 24x18 of rank 18.                                (4.1)
```

The exact least common denominators of all rows of a solution `Y` are

```text
B growth:       d_min=6,
R growth:       d_min=24.                            (4.2)
```

These are minima, not denominators of an arbitrary linear solve.  The
checker computes a row HNF `H=T A`; the nonzero rows of `H` form a basis of
`row_Z(A)`.  The unique coefficients of each tail row in that basis have
denominator equal to the order of its class modulo `row_Z(A)`.  Taking the
least common multiple over the tail gives (4.2).

For reproducibility, the complete nonzero Smith lists are

```text
SNF(A)=(1^11,2,2,2,2,4,4,48),
SNF([A;B_B])=(1^11,2,2,2,2,4,4,8),
SNF([A;B_R])=(1^12,2,2,2,2,2,2).                    (4.3)
```

The exact maximum row `l1` norms of the canonical HNF lifts are

```text
B growth: 27313013994884365/3,
R growth: 2884730344566763.                          (4.4)
```

Equation (4.4) is canonical-lift norm data, not a claim of minimum norm
among all kernel-modified lifts.  In contrast, (4.2) is genuinely minimal.

The actual finite constant-line consumer has exponent `3`.  Both minimum
denominators in (4.2) have a 2-primary part and therefore cannot be charged
to that same `Z/3Z` consumer.  A different adjacent BIR consumer would have
to be constructed and identified on the same object; merely clearing (4.2)
would double-count an unproved finite factor.

## 5. General stable colour recurrence

Put `n=ME` and

```text
P_B(T)=prod_(m=0)^(M-1) (T-2^m)^E
      =T^n+c_1 T^(n-1)+...+c_n.                     (5.1)
```

For fixed `(t,r)`, every production row as a function of colour `j` is a
linear combination of `2^(mj) j^k`, `m<M,k<E`.  Hence (5.1) annihilates it.
If `B>=n-1`, the new colour row has the integral expression

```text
row(t,B+1,r)=-sum_(ell=1)^n c_ell
                         row(t,B+1-ell,r).           (5.2)
```

Thus (5.2) emits an explicit integer `Y_B`.  Because the roots in (5.1) are
positive, its exact maximum row norm is

```text
||Y_B||_(row,1)=prod_(m=0)^(M-1)(1+2^m)^E-1.         (5.3)
```

At the first threshold `B=n-1`, the transported constant acquires tail
coefficient

```text
|c_n|=2^(E M(M-1)/2).                                (5.4)
```

For `B>=n`, (5.2) uses no colour-zero row and fixes the primitive constant
line literally.  At the threshold it instead transports the primitive
constant by the same unimodular target shear; it does not destroy it.

## 6. General stable ordinary-jet recurrence

Similarly let

```text
P_R(T,U)=prod_(m=0)^(M-1)(T-mU)^E
        =T^n+c_1 U T^(n-1)+...+c_n U^n.              (6.1)
```

The ordinary derivative packets are exponential-polynomial sequences, so
for `R>=n-1`, coefficient extraction gives

```text
row(t,j,R+1)=-sum_(ell=1)^n c_ell
                         row(t-ell,j,R+1-ell),       (6.2)
```

with terms of negative `t` omitted.  The additional top-`t` rows with old
jet label are structural zero rows.  Formula (6.2) gives an integer `Y_R`
with exact maximum row norm

```text
||Y_R||_(row,1)=(M!)^E-1.                            (6.3)
```

It has zero constant column, so the target shear fixes the constant vector.

For the selected evaluation `(u0,j0,r0)=(3,0,0)`, colour growth has no
evaluation support on its tail.  Under `R` growth the only tail coordinate
with `(j,r)=(0,0)` is a structural zero top-`t` row, and its row of `Y_R` is
zero.  Therefore the transformed evaluation remains the same augmentation,
and its pairing with the transported constant remains one.

## 7. Height ledger and the actual joint window

The current joint scaling is

```text
B~N^(3/5),       R~N^(6/5),
E~N^(32/25),     M~N^(33/50),
u=27/20.                                             (7.1)
```

Therefore

```text
ME~N^(97/50),                                      (7.2)
```

which is asymptotically larger than both `B` and `R`.  Neither stable
recurrence (5.2) nor (6.2) is available on the actual family.

Even if the cutoffs were enlarged to cross the threshold, (5.3) and (6.3)
give

```text
log ||Y_B|| =Theta(E M^2)=Theta(N^(13/5)),
log ||Y_R|| =Theta(E M log M)
             =Theta(N^(97/50) log N),                (7.3)
```

both supercritical relative to `N^u`.  These recurrences prove eventual
integral solvability but do not provide a usable all-window height bound.

This rules out the presently proposed Schur route in its literal form.  It
does not rule out a non-coordinate, multi-degree contraction with additional
signed differential structure.

## 8. Gate status

```text
actual target-only B/R Schur equation B=YA          FAILS over Q;
actual augmented defect rank                         4 in both directions;
best literal defect denominator                      8 for B, 1 for R;
actual synchronized source equation C=AZ            PROVED integrally;
saturated small-window minimum denominators          6 and 24;
same actual BIR index 3 absorbs those denominators   FALSE;
stable integral recurrence                           PROVED;
stable recurrence compatible with current scaling   FALSE;
complete signed four-face Schur complex              OPEN;
Gate I                                               OPEN.
```

Run

```text
python computations/t4_actual_production_schur_equations.py
```

The checker constructs all literal blocks, computes exact ranks, complete
small Smith lists, row-Hermite minimum denominators, canonical lift norms,
both stable recurrences, and the constant/evaluation transport.  It reports
`complete_four_face_complex_claimed=False` and
`T4_ACTUAL_PRODUCTION_SCHUR_EQUATIONS=PASS`.
