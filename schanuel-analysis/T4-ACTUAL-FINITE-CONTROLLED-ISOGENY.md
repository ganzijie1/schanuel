# Actual endpoint to finite raw T2: controlled-isogeny audit

Date: 2026-11-26

## 1. Verdict

For the actual `144x1164` endpoint, the finite extension block and the raw
T2 coefficient-Toeplitz block can be compared explicitly.

In the existing literal basis the endpoint already has zero coupling:

```text
M=diag(a1,R),               C=0.                     (1.1)
```

Thus the augmented-extension shears are exactly `X=Y=0`.  The raw block
`a1:Z^108->Z^16` is an index-three controlled isogeny of the finite T2 map
`Phi:Z^18->Z^16`, after adding five zero source directions for each of the
18 production labels.  Explicit integral source and target maps satisfy

```text
T M=D_T2,fin S,             T=I,                     (1.2)
T[M|-E]=[D_T2,fin|-E]diag(S,1).                      (1.3)
```

The source map has inverse denominator 3 and fixed one-norm bounds

```text
||S||_1=10,             ||S^(-1)||_1=4.              (1.4)
```

These bounds are independent of the number of repeated production labels.

For the raw coefficient Euclidean metric used in
`T2-LIFTED-GRAM-LEVERAGE.md`, the exact finite T2 leverage and its pullback
to the actual constant quotient are

```text
lambda_T2(E)=32317/2337,
Gram_pull(Q_actual)=3^2 lambda_T2(E)=96951/779.       (1.5)
```

This closes a finite raw-`Phi_q` controlled-isogeny and Gram-pullback test.
The companion `T4-ACTUAL-EVALUATION-ROW-INTERTWINING.md` now supplies the
coefficient-evaluation row on this finite diagram.  The present result does
**not** identify the all-parameter weighted falling/Birkhoff T2 metric,
descend that row through an arbitrary relation endpoint, or prove an
asymptotic all-window comparison.

## 2. Extraction of the coupling block

Recall the literal endpoint formula

```text
M=[I_9 tensor a1 | d_K tensor I_16].                 (2.1)
```

The first `K_0` coordinate is the constant coordinate, and the first 108
source columns are its copy of the conormal source.  Split

```text
Y=Y_raw direct-sum Y_ext,       dim=(16,128),
X=X_raw direct-sum X_ext,       dim=(108,1056).       (2.2)
```

The constant row of `d_K` is zero, while `I_9 tensor a1` is diagonal in the
`K_0` index.  Therefore (2.1) becomes

```text
M=[a1  0; 0  R],
R=[I_8 tensor a1 | d_K,nonconstant tensor I_16].     (2.3)
```

Consequently the finite augmented-extension data are

```text
P=a1,       C=0,       R as in (2.3),
X=0,        Y=0.                                      (2.4)
```

The equation `C=PX+YR` is satisfied integrally and with zero height.  This
is stronger than merely showing that its class is killed by a finite
exponent.

The point is finite and basis-specific: it follows from the split complete
four-face complex used in this prototype.  It does not imply that the
coupling `C_N` vanishes in the general forward-closed endpoint.

## 3. Stabilized finite T2 block

The finite production matrix in this endpoint has parameters

```text
q=2, A=1, B=1, L=2, K=3
```

and is exactly the T2 coefficient-Toeplitz matrix

```text
Phi:Z^18 -> Z^16.                                    (3.1)
```

For each production label add five zero source directions and order its six
coordinates by the conormal roles.  Define

```text
P_T2,stab[:,6j]=Phi[:,j],
P_T2,stab[:,6j+r]=0,          1<=r<=5.               (3.2)
```

Thus `P_T2,stab:Z^108->Z^16` is a based stabilization of the literal finite
T2 map.  Stabilize the full endpoint by retaining the same split extension:

```text
D_T2,fin=diag(P_T2,stab,R).                           (3.3)
```

No T2 metric has yet been assigned in (3.2)--(3.3); these equations are
purely integral map data.

## 4. Explicit controlled source map

The evaluated conormal coefficient row is

```text
c=(3,-9,0,0,-3,9)=3(1,-3,0,0,-1,3).                 (4.1)
```

Use the exact block

```text
U_6=
[3 -9 0 0 -3 9]
[0  1 0 0  0 0]
[0  0 1 0  0 0]
[0  0 0 1  0 0]
[0  0 0 0  1 0]
[0  0 0 0  0 1].                                    (4.2)
```

It satisfies

```text
det(U_6)=3,
denominator(U_6^(-1))=3,
||U_6||_1=10,
||U_6^(-1)||_1=4.                                   (4.3)
```

Let

```text
S_raw=direct-sum_(j=1)^18 U_6,
S=diag(S_raw,I_1056),        T=I_144.                (4.4)
```

By construction,

```text
P_T2,stab S_raw=a1,                                  (4.5)
T M=D_T2,fin S.                                      (4.6)
```

The map is integral and injective with finite cokernel, and becomes a based
isomorphism over `Z[1/3]`.  It is not an integral unimodular equivalence:

```text
det(S_raw)=3^18.                                     (4.7)
```

Equation (4.7) is a transverse full-source index, not the rank-one finite
charge.  The common denominator of the inverse is only 3, the operator norm
is that of one block rather than its eighteenth power, and the induced map
on the primitive constant quotient has index exactly 3.

## 5. Constant augmentation and quotient index

Both targets use the same primitive coordinate `E=e_(0,0,0)` in the
constant `K` block.  Since `T=I`, equation (4.6) immediately extends to

```text
T[M|-E]=[D_T2,fin|-E]diag(S,1).                      (5.1)
```

Let

```text
x=(1,2,-3,0,-2,2,0,...,0)^T in Z^18,
Phi x=E.                                             (5.2)
```

The actual integral lift `z` has those coefficients in the first role of
the corresponding labels and satisfies `a1 z=3E`.  The source map obeys

```text
S_raw z=3 z_T2,primitive,                            (5.3)
P_T2,stab z_T2,primitive=E.                          (5.4)
```

Thus the actual quotient lattice maps to three times the primitive T2
quotient lattice.  This recovers exactly the already proved image ideals

```text
im(a1) intersect Z E=3Z E,
im(P_T2,stab) intersect Z E=Z E.                     (5.5)
```

The rank-one isogeny degree is 3.  Charging the transverse determinant
`3^18` in the product formula would be an error.

## 6. Finite raw T2 metric pullback

Formula (3) of `T2-LIFTED-GRAM-LEVERAGE.md` fixes the finite raw T2 source
coordinates and uses their coefficient Euclidean norm.  On the stabilized
source of (3.2), assign the identity Gram; the added zero directions and the
split extension cannot lower the raw constant equation and take value zero
at its minimum.

The exact pullback to the actual source is

```text
G_pull=S^T S.                                        (6.1)
```

On the raw block,

```text
a1 (S_raw^T S_raw)^(-1) a1^T
 =P_T2,stab P_T2,stab^T
 =Phi Phi^T.                                         (6.2)
```

After deleting the two zero target rows, exact inversion gives

```text
min_(Phi y=E)||y||_2^2=32317/2337.                   (6.3)
```

The actual oriented quotient generator solves `Mx=3E`; therefore (6.1)--
(6.3) give

```text
Gram_pull(Q_actual)=9*32317/2337=96951/779.          (6.4)
```

This differs from the standard actual-source Euclidean prototype
`32317/46740` because (6.1) is a different, explicitly justified metric.
The comparison is an exact pullback, not an inference from Smith data.

## 7. What remains untyped globally

The construction above supplies all fields for one finite raw packet:

```text
M,E,Phi,P_T2,stab,R,C=0,S,T,G_T2,raw=I,G_pull.
```

It does not supply the following global CommonRoyCertificate fields:

1. the all-cutoff stabilized endpoint `D_T2,N` with the actual returned-face
   and arbitrary-relation bases;
2. the all-parameter weighted falling/Birkhoff Gram `G_T2,N` on that source;
3. descent of the companion raw coefficient row to every arbitrary-relation
   endpoint, and the all-window identity
   `lambda_T2,N T_N=lambda_actual,N` when `C_N` is nonzero;
4. a uniform coupling `C_N` and controlled solution of the extension equation
   when the general endpoint is not split;
5. proof that the inverse denominator is already contained in the global
   finite divisor for every relation prime and cutoff;
6. Roy full-box smallness and subcritical pullback bounds on this same family.

In particular, `G_T2,raw=I` here is not being substituted for the missing
weighted Birkhoff metric.  It is the literal finite coefficient metric of
the raw `Phi_q` theorem.  The weighted global field remains absent, so CRC-7
and Gate I remain open.

## 8. Exact checker

Run

```text
python computations/t4_actual_finite_controlled_isogeny.py
```

It emits

```text
T4_ACTUAL_FINITE_CONTROLLED_ISOGENY=PASS
```

only after checking `C=0`, the exact controlled block, inverse denominator
and norms, the full and constant-augmented intertwining identities, the
rank-one quotient index, and the raw T2 Gram pullback.
