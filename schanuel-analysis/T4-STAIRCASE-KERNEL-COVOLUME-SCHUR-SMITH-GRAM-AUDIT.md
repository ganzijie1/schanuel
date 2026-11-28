# Staircase common kernel: Schur, Smith, and Gram covolume audit

Date: 2026-11-28

## 0. Verdict

Let `A` be the `T` by `n` raw jet matrix, let `C` contain the rows in a
finite short-dual staircase `S`, and put

```text
L=ker_Z A,
L_S=ker_Z [A;C],
Delta(R)=gcd of the maximal minors of R,
P_L=I-A^t(AA^t)^(-1)A.                             (0.1)
```

Assume `A` and `[A;C]` have full row rank.  There is an exact identity

```text
covol(L_S)/covol(L)
 =det(C P_L C^t)^(1/2)/(Delta([A;C])/Delta(A)).    (0.2)
```

The numerator is the Euclidean Schur--Gram volume.  The denominator is the
Smith index of the row image `C(L)` in `Z^|S|`.  They are different objects
and neither can be replaced by the other.

Ordering the staircase rows gives the equivalent orthogonalized formula

```text
covol(L_S)/covol(L)=product_r rho_r/g_r,            (0.3)
```

where `rho_r` is the Euclidean distance of the new row from the span of all
previous rows and `g_r` is its image gcd on the previous saturated kernel.

For the certified short staircase, Hadamard and the primorial bounds prove
the one-sided estimate

```text
log covol(L_S)-log covol(L)
 <=-Omega(T^2/log T).                               (0.4)
```

Primitivity gives only

```text
-log covol(L)<=log covol(L_S)-log covol(L),         (0.5)
```

which is `-O(T^2)` at the active scale.  Thus the desired two-sided bound

```text
abs(log covol(L_S)-log covol(L))=O(T^2/log T)       (0.6)
```

is **not proved**.  It requires a quantitative lower bound for the Schur
Gram determinant relative to the complete Smith index.

There is a genuine angle-degeneration mechanism inside the raw jet family.
The one-node-order moment subfamily has normalized Gram determinant
`exp(-Theta(R^2))`, as follows from the Hilbert determinant.  For the active
first frontier level `R=T/log T`, this contributes only
`T^2/(log T)^2`, below the missing scale.  It therefore disproves any
uniform-angle shortcut but is not an active-scale counterexample to (0.6).

```text
KERNEL_COVOLUME_SCHUR_SMITH_FORMULA:               PROVED
ROW_IMAGE_INDEX_DELTA_RATIO:                       PROVED
ORTHOGONALIZED_RHO_OVER_G_PRODUCT:                 PROVED
SHORT_STAIRCASE_COVOLUME_CHANGE_UPPER:             -Omega(T^2/log_T)
PRIMITIVE_KERNEL_COVOLUME_CHANGE_LOWER:            -O(T^2)
TARGET_TWO_SIDED_T2_OVER_LOGT_BOUND:               OPEN
RAW_JET_ANGLE_DEGENERATION:                        exp(-Theta(R^2))_HILBERT_MODEL
ACTIVE_ANGLE_DEGENERATION_COUNTEREXAMPLE:          NOT_OBTAINED
COMPLETE_SMITH_INDEX_UPPER_BOUND:                  NOT_OBTAINED
SCHANUEL_PROVED:                                   FALSE
```

## 1. Saturated-kernel covolume formula

For any full-row-rank integer matrix `R` with `r` rows,

```text
covol(ker_Z R)=det(RR^t)^(1/2)/Delta(R).            (1.1)
```

This follows from Smith normal form, or from Cauchy--Binet after passing to
the primitive row lattice.  It is important that `Delta(R)` appears: the
formula `sqrt(det(RR^t))` alone is valid only for a primitive row lattice.

Apply (1.1) to `A` and `B=[A;C]`.  The block Gram determinant identity gives

```text
det(BB^t)=det(AA^t) det(CP_LC^t).                  (1.2)
```

Taking the quotient of the two instances of (1.1) proves (0.2).

The homomorphism

```text
C:L -> Z^q,  q=number of rows of C,                (1.3)
```

has full-rank image.  Its index is

```text
[Z^q:C(L)]=Delta([A;C])/Delta(A).                  (1.4)
```

This is the multirow determinantal-divisor image formula.  For `q=1` it is
the familiar gcd of the functional on `L`.

## 2. Layerwise Schur and Smith factors

Write the rows of `C` as `c_1,...,c_q`, set

```text
A_0=A, A_r=[A;c_1;...;c_r],
rho_r=distance(c_r, rowspace_R A_(r-1)),
g_r=Delta(A_r)/Delta(A_(r-1)).                     (2.1)
```

Gram--Schmidt and telescoping Smith divisors give

```text
det(CP_LC^t)^(1/2)=product_r rho_r,
Delta([A;C])/Delta(A)=product_r g_r.               (2.2)
```

This proves (0.3).  The factor `g_r` is exactly the positive generator of
`c_r(ker_Z A_(r-1))`; it can exceed the gcd of `c_r(L)` because the domain
shrinks at every layer.

For a staircase row `c_r=ell_(k,a)`,

```text
rho_r<=||ell_(k,a)||_2,                             (2.3)
g_r is divisible by gcd ell_(k,a)(L),               (2.4)
```

and the latter contains the certified primorial.  Hence every certified
frontier pair supplies

```text
log(rho_r/g_r)<=-Omega(T/k).                       (2.5)
```

Summing over the staircase proves (0.4).  Notice that possible small angles
or extra Smith factors only make the ratio in (0.2) smaller; they do not
invalidate the upper bound.

## 3. The unconditional lower bound

Both `L` and `L_S` are saturated sublattices of the ambient `Z^n`.  The Gram
determinant of an integral basis is a positive integer, so

```text
covol(L_S)>=1.                                      (3.1)
```

Therefore

```text
log(covol(L_S)/covol(L))>=-log covol(L).            (3.2)
```

The same bound follows directly from Cauchy--Binet:

```text
det([A;C][A;C]^t)>=Delta([A;C])^2.                 (3.3)
```

At the active scale `log covol(L)=Theta(T^2)`, (3.2) is weaker by a factor
`log T` than the requested lower bound.  Neither row independence nor the
individual short-dual estimates improve (3.2).

A sufficient missing statement would be either

```text
log(Delta([A;C])/Delta(A))
 <= certified primorial mass +O(T^2/log T),         (3.4)
```

together with a Schur lower bound, or directly

```text
log det(CP_LC^t)^(1/2)
 >=log(Delta([A;C])/Delta(A))-O(T^2/log T).         (3.5)
```

No such estimate is currently available.

## 4. Exact finite certificates

Small exact cases already show that the three quantities differ.  For
`(m,B,T)=(3,4,5)` and staircase lengths `[3,1]`, exact Smith and rational
Schur computation give

```text
Delta(A)=2,
Delta([A;C])=1152,
row-image index=576,
det(CP_LC^t)=372148992000/254531917,
log(covol(L_S)/covol(L))=-2.712295995... .          (4.1)
```

For `(m,B,T)=(4,5,7)` and lengths `[3,2,1]`,

```text
Delta(A)=8,
Delta([A;C])=49766400,
row-image index=6220800,
log(covol(L_S)/covol(L))=-7.580890243... .          (4.2)
```

These are fixed low-memory certificates, not extrapolations to the active
scale.

## 5. A rigorous angle-degeneration model

Take the raw family with `m=1`, base row `F_0`, and added rows

```text
ell_(1,a)=F_(a+1), 0<=a<R.                         (5.1)
```

After scaling the spectral nodes `j=0,...,B` by `B` and then letting
`B` tend to infinity for fixed `R`, the Gram matrix of
`1,x,...,x^R` converges to the Hilbert moment matrix

```text
H_(i,j)=integral_0^1 x^(i+j) dx=1/(i+j+1).         (5.2)
```

Projecting away `F_0` takes the Schur complement of the `(0,0)` entry.  The
Hilbert determinant formula is

```text
det H_(R+1)
 =product_(i=0)^R (i!)^4/((2i)!(2i+1)!).           (5.3)
```

Stirling's formula yields

```text
log det H_(R+1)=-2(log 2)R^2+O(R log R).           (5.4)
```

Dividing by the diagonal entries changes the logarithm by only
`O(R log R)`.  Hence the normalized Schur--Gram angle volume is

```text
exp(-(log 2)R^2+O(R log R)).                       (5.5)
```

For each `R`, choosing a sufficiently large finite integer `B` preserves
this bound up to a fixed factor.  Thus this is an actual sequence of finite
raw jet matrices with quadratic angle loss.

This example proves that independence and individual row norms cannot give
a polynomial or `exp(-O(R log R))` angle lower bound.  It is not itself an
active primorial example: `m=1,T=1` has no eligible primes above `B`.
Moreover, substituting the active first-level length `R=T/log T` into (5.5)
gives `T^2/(log T)^2`, still below `T^2/log T`.  A degeneration coupling all
levels of the full staircase strongly enough to produce `Omega(T^2)` loss
has not been proved.

## 6. What is proved about the active staircase

Let `q=Theta(T)` be the number of independently certified frontier rows.
Combining Sections 2 and 3 gives the rigorous interval

```text
-Theta(T^2)
 <=log covol(L_S)-log covol(L)
 <=-Omega(T^2/log T).                              (6.1)
```

The right inequality certifies removal of the short quotient.  The left
inequality only uses ambient integrality.  The interval is too wide to
declare the common bulk metrically affordable.

The next viable target is a staircase-specific lower bound for the
orthogonal pivots after dividing by the **complete** successive Smith
factors:

```text
sum_r log(g_r/rho_r)=O(T^2/log T).                 (6.2)
```

A bound only for `rho_r`, or only for the primorial part of `g_r`, is
insufficient.

## 7. Reproduction

Run

```powershell
python computations/check_t4_staircase_kernel_covolume_schur_smith_gram.py
```

The checker verifies the exact Schur--Smith formula, its layerwise
factorization, the two fixed rational certificates, the universal bounds,
and the quadratic Hilbert angle degeneration using only small exact matrices.
