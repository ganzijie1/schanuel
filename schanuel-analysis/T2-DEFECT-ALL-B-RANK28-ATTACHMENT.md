# T2 central defect: all-B rank-28 attachment theorem

Date: 2026-11-26

## 1. Verdict

For every central parameter `B>=5`, the completed odd defect and completed
even defect-plus-recovery map have exact rational rank 28:

```text
D_B : wedge^4 Q^10 -> wedge^2 Q^10,
rank D_B = 28.                                        (1.1)
```

Equivalently, for the two compatibility rows `K_B` and completed target map
`T_B`,

```text
rank [T_B;K_B]=10.                                    (1.2)
```

The proof uses the already-proved selected-mode determinant formula and a
fixed finite cover of 45 small charts.  It does not use interpolation or
promote the finite samples `B=5,...,12` to a theorem.  All clearing,
saturation and chart inverse heights are polynomial in `B`.

This closes all-`B` rank-28 primitive attachment.  It does not prove that
the projections of the rank-28 image have the full seven layer ranks
`(4,9,9,13,5,4,1)` for every `B`; that stronger incidence statement remains
certified only at `B=5,6`.

## 2. The completed regular transfer

Write `A(c,m)` for the `20x10` selected-mode block.  The proved identity in
`T2-Q-INITIAL-BLOCK-CHAIN.md` is

```text
Delta(c;m,n)=det[A(c,m) A(c,n)]
 = c^36 m^3 n^3 (m-n)^14 (m+n)^2
   (m^2+n^2)(m^2-mn+n^2)(m^2+4mn+n^2)
   (2m^2-mn+2n^2)/2985984.                           (2.1)
```

Every factor is positive for `c,m,n>0`, `m!=n`.  Hence the completed solve

```text
[A(c,l) A(c,m)] [X;Y] = -A(c,r)                     (2.2)
```

has an invertible first component `X` whenever `l,m,r` are distinct positive
modes.  Indeed block determinant comparison gives

```text
det X = +/- Delta(c;m,r)/Delta(c;l,m),                (2.3)
```

so it cannot vanish.  Formula (2.1) also makes (2.3) a fixed-degree rational
function with polynomial numerator, denominator and reciprocal height on the
admissible integer ray.

## 3. Odd branch

For `B=2j-1`, `j>=3`, the canonical completed output is the first component
of (2.2) at

```text
c=j,   (l,m,r)=(B-1,B,B+1).                          (3.1)
```

Thus `T_B` is invertible by (2.3).  Consequently (1.2) holds without using
the compatibility rows.  This is one fixed `10x10` chart for every odd `B`.

## 4. Even branch and the 45-chart cover

For `B=2j`, let `U_B` be the first completed transfer at colour `j`:

```text
(l,m,r)=(B,B+1,B+2).
```

Let `V_B` be the next completed transfer at colour `j+1`:

```text
(l,m,r)=(B-2,B-1,B).
```

Both `U_B,V_B` are invertible by (2.3).  Let

```text
P_8=[I_8 0],       P_2=[0 I_2],       R_B=V_B[:,0:8].                (4.1)
```

This factorization is an all-parameter identity from the definitions, not a
finite regression.  Namely

```text
unselected_mode_block(c,B)=A(c,B)[:,0:8].             (4.2)
```

Both recovery and the completed transfer left-multiply their right-hand
sides by the same inverse matrix
`[A(j+1,B-2) A(j+1,B-1)]^(-1)`.  Selecting the first eight columns commutes
with that multiplication, so recovery is identically
`V_B[:,0:8]=R_B`.  Likewise `missing_coordinate_constraints` defines the
even compatibility rows to be the last two rows of the first completed
output.  Therefore, before invertible source and target frame changes, the
actual even maps are

```text
T_B=R_B P_8 U_B,          K_B=P_2 U_B.                (4.3)
```

Since `V_B` is invertible, its first eight columns `R_B` are independent.
If a vector `x` lies in the kernel of the vertical stack in (4.3), then
`y=U_B x` satisfies `P_2y=0`, so `y=(z,0)`, and
`R_BP_8y=R_Bz=0`.  Column independence gives `z=0`, hence `x=0`.  This proves
(1.2) for every even `B`.

For a based finite cover, let `I` run over the 45 eight-element subsets of
the ten recovery rows.  Select those eight rows of `T_B` and both rows of
`K_B`.  The resulting minor is

```text
M_I(B)=+/- det(R_B[I,:]) det(U_B).                    (4.4)
```

At least one `det(R_B[I,:])` is nonzero because `rank R_B=8`.  Thus the same
fixed list of 45 charts covers every even parameter.  No assertion that one
particular chart works for all `B` is needed.

## 5. Rank 28

The two independent rows of `K_B` give

```text
dim ker K_B=8,
image(i_(K_2)i_(K_1):wedge^4 Q^10 -> wedge^2 Q^10)
  =wedge^2 ker K_B,
dim wedge^2 ker K_B=binomial(8,2)=28.                 (5.1)
```

Equation (1.2) is exactly injectivity of `T_B` on `ker K_B`.  Therefore its
second exterior power is injective on (5.1), proving (1.1).

All frame, colour-gauge and target-coordinate changes used in the literal
map are invertible, so they preserve this rank argument.

## 6. Polynomial integral height

The matrices in (2.2) have fixed size and polynomial entries in the affine
parameters.  Their denominators under Cramer solve are controlled by the
nonzero determinants (2.1).  Hence `U_B,V_B`, their inverses and every minor
in the finite cover (4.4) have fixed-degree rational-function height.

After clearing one common polynomial-size denominator, each nonzero chart
minor has an integral numerator of absolute value at least one.  Therefore
the reciprocal of the selected nonzero chart, the determinantal-divisor
saturation index, and a primitive Hermite basis all have polynomial height.
The logarithmic lattice cost is

```text
O(log(B+1)).                                          (6.1)
```

This is a local all-`B` cost.  It is not a bound for a product of `O(B)`
bulk inverse norms and supplies no cap-to-bottom energy inequality.

## 7. Remaining boundary

Closed:

```text
all-B rank[T_B;K_B]=10;
all-B full defect rank 28;
one odd chart and a fixed 45-chart even cover;
polynomial clearing, reciprocal-chart and primitive-lattice height.   (7.1)
```

Open:

```text
compatibility with the changing-mode lattice bundle;
cap-to-bottom energy and the stabilized G_T2,N;
the based map to the actual T4 quotient;
CommonRoy Gate I and Schanuel's conjecture.                           (7.2)
```

The omitted all-`B` layer-projection line is subsequently closed in
`T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md`.

## 8. Checker

Run

```text
python computations/t2_defect_all_b_rank28_attachment.py
```

The checker verifies the positive determinant factors, the Schur determinant
ratio, the definitional recovery factorization, the 45-chart identity on
small abstract exact matrices, and the
exterior rank `binomial(8,2)=28`.  It performs no symbolic `45x210`
calculation.  Finite numerical `B` values are regression tests only and are
not used as proof of the all-parameter statement.
