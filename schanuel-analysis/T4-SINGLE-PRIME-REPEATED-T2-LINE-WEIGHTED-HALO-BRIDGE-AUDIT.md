# Single-prime repeated-T2-line weighted halo bridge

Date: 2026-11-28

## 0. Verdict

The single-prime Hasse redesign permits a weighted T2 endpoint that was not
available to the old scalar evaluation.  Instead of folding all Hasse levels
back to one scalar T2 chain, take a direct sum of `2r` copies of one fixed,
actual finite T2 exterior chain and retain its top exterior determinant.

For the exact `B=5` packet, saturation gives a primitive post-defect line

```text
Z p_* subset Lambda^2 Z^10
```

and the actual local weighted Gram restricts to a positive rational number

```text
q_*=p_*^t G45_(3,5) p_*>0.                           (0.1)
```

Let `U_p` be the complete `2r` by `2r` Hasse translation matrix.  On the
direct sum of the actual line copies, the based grade map has weighted Gram

```text
G_grade=q_* U_p^t U_p.                               (0.2)
```

Split the columns into the old degrees `0,...,r-1` and the halo degrees
`r,...,2r-1`.  The projected halo Schur complement is

```text
Q_H=q_* U_11^t U_11,      det Q_H=q_*^r,             (0.3)
```

where `U_11` is the lower-right Hasse translation block and has determinant
one.  Thus the actual old/halo cross Gram is emitted and cancelled exactly;
its normalized determinant is independent of the large prime `p`.

Each summand retains the actual T2 bottom return.  If its nonzero restriction
is `delta_*`, the bottom map on the full endpoint is `delta_* U_p`, with
determinant `delta_*^(2r)`.  No scalar fold, gcd collapse, or cross-parameter
identification is used.

```text
REPEATED ACTUAL T2 EXTERIOR-LINE OBJECT:             CONSTRUCTED
SINGLE-PRIME HASSE GRADE MAP:                        UNIMODULAR
LITERAL PRODUCTION/GAMMA2 COMMUTING SQUARE:          PROVED
ACTUAL OLD/HALO CROSS GRAM:                          EXPLICIT
PROJECTED HALO SCHUR DETERMINANT:                    q_*^r
DEPENDENCE OF NORMALIZED SCHUR DETERMINANT ON p:     NONE
ACTUAL BOTTOM EXTERIOR RETURN:                       NONZERO
MULTINODE OR SCALAR FOLD REQUIRED:                   FALSE
FINITE HIGH-PRECISION ORBIT-TO-GRADE ATTACHMENT:     CONSTRUCTED
LITERAL T4 CHAIN LIFT OF THAT ATTACHMENT:            OPEN
ROWWISE FACTORIAL/ADELIC LEDGER:                     OPEN
SCHANUEL PROVED:                                     FALSE
```

## 1. One actual weighted line

Use the integral post-defect frame of the exact odd packet `B=5`.  Its
primitive Pluecker vector is `p_*`.  The local seven-layer lattice bundle has

```text
F_(j,m)=S_m diag(j^w),
G45_(j,m)=(wedge^2 F_(j,m))^(-t)(wedge^2 F_(j,m))^(-1).
```

At the actual post-defect parameters `(j,m)=(3,5)`, exact arithmetic gives

```text
q_*=
1056932793185676481130030305204977552183871340468103821732692812658785182573475918537533434006633772323444
/
8303765625.                                           (1.1)
```

This is not a declared Euclidean substitute: it is the restriction of the
existing transported weighted T2 fibre Gram to the actual primitive line.

Let `L_*^sat:Gamma^2(Mat_2 Z)->Lambda^2 Z^10` be the saturated divided-square
map.  In the unimodular split basis `Q=[ad|ker L_*^sat]`, the transverse
completion satisfies

```text
Q^t ((L_*^sat)^t G45 L_*^sat+C_perp^t C_perp) Q
 =diag(q_*,I_9).                                     (1.2)
```

Hence every repeated summand is a positive based object, with no hidden
kernel metric or denominator.

## 2. Hasse assembly on actual copies

Put `n=2r` and take `n` direct-sum copies of (1.2).  In grade coordinates
let

```text
M=3 I_n,
U_p[k,j]=binom(j,k)p^(j-k),
S(z_j)=3 sum_k U_p[k,j] ad_k,
T(E_j)=sum_k U_p[k,j] p_*,k.                         (2.1)
```

Writing `D=direct_sum L_*^sat`, the literal square is

```text
D S=T M.                                             (2.2)
```

All maps are integral.  Since `p_*` is primitive and `U_p` is unimodular,
`T` has primitive rank `n`.  This is a determinant-valued endpoint, not `n`
estimates of one scalar endpoint.

The target summands are mutually orthogonal by the direct-sum metric, so

```text
T^t G_target T=q_* U_p^t U_p,
S^t G_source S=9q_* U_p^t U_p.                      (2.3)
```

The factor nine belongs to the actual production map `3I_n`; it is not an
extra metric loss.

## 3. Exact cross Gram and Schur complement

Relative to the degree split, Hasse translation is block upper triangular:

```text
U_p=[U_00 U_01; 0 U_11],
det U_00=det U_11=1.                                 (3.1)
```

The old columns span the first `r` target copies because `U_00` is
unimodular.  Orthogonally projecting the halo columns against that span
deletes their first `r` block rows and leaves `U_11`.  Therefore the actual
cross block is

```text
C=q_* (U_00^t U_01),                                (3.2)
```

and direct Schur reduction gives (0.3).  In particular,

```text
det(q_* U_p^t U_p)=q_*^(2r),
det(old Gram)=q_*^r,
det(projected halo Gram)=q_*^r.                      (3.3)
```

The large entries `p^(j-k)` affect individual coordinates but not the
normalized determinant.  Even a coarse entry/inverse ledger costs only
`O(r^2 log p)=N^(6/5+o(1))`, below the active gain exponent `39/20`.

## 4. Actual bottom return

Let `beta_*` be the actual `B=5` bottom exterior covector transported back
to the post-defect fibre.  The checked primitive restriction is

```text
delta_*=beta_*(p_*)
 =92870746128082648078624681843378474556399010528 !=0. (4.1)
```

On the repeated target the actual bottom map is `direct_sum beta_*`.  Its
restriction to (2.1) is

```text
delta_* U_p,
det(delta_* U_p)=delta_*^(2r).                       (4.2)
```

Thus every summand is an actual T2 line-to-line-to-scalar chain and the full
top exterior survives.  Repetition contributes only `O(r)` logarithmic cost
from the fixed saturation content, `q_*`, and `delta_*`.

The old rank-one collapse occurred only after applying one common scalar
evaluation to all grades.  Equation (4.2) retains the `2r` bottom coordinates
until exteriorization, so that obstruction does not apply.

## 5. Remaining interface

This bridge closes the weighted metric problem for the native Hasse grade
object.  The finite coefficient-fibre attachment has since been constructed:
the two-channel derivative orbit maps integrally to these actual repeated
lines, and Hasse multiplication owns selected-prime depth `2rT-r^2`.  It
does not yet prove that the literal T4 totalization uses this grade basis.
The remaining theorem is

```text
HighPrecisionOrbitToRepeatedT2Lines:
  attach the literal T4 relation/conormal/four-face maps to (2.2);
  give the same full-rank matrix a nonzero Roy-small analytic top exterior;
  book the old F_T owner, relative F_L/F_T charge, orbit Smith index and
  metric comparison once on that same adelic section.
```

This is strictly narrower than constructing a positive weighted Gram on the
entire raw T2 coefficient source.  The proof only consumes the emitted
determinant-valued Hasse packet, so transverse raw directions are irrelevant.

## 6. Reproduction

Run

```powershell
python computations/check_t4_single_prime_repeated_t2_line_weighted_halo_bridge.py
```

The checker reconstructs the exact `B=5` line, its transported weighted
Gram, divided-square transverse completion and actual bottom return.  It then
checks (2.2)--(3.3) on a confluent packet and verifies the determinant and
height ledgers.
