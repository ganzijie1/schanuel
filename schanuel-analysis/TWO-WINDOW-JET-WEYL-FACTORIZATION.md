# Two-window jet--Weyl factorization

Date: 2026-11-25

## 1. Setup

Let

```text
P_(A,B)={P(X,Y): deg_X P<=A, deg_Y P<=B},
n=(A+1)(B+1),
eta_j=2^j.
```

Use the divided `X`-jet data isomorphism

```text
V:P_(A,B)->Q^n,
(VP)_(j,r)=(partial_X^r P)(j,eta_j)/r!,
0<=j<=B, 0<=r<=A.                                  (1)
```

Its matrix in the monomial basis is the first square selector window at
`U=0`, hence it is invertible.  Let `E=Y partial_Y` on `P_(A,B)` and put

```text
C=V E V^(-1).                                       (2)
```

On jet data define the divided lowering operators

```text
(H_s z)_(j,r)=z_(j,r-s)/s!,
H_s=0 for r<s.                                      (3)
```

Equivalently, if `(Lz)_(j,r)=z_(j,r-1)`, then `H_s=L^s/s!`.

## 2. Exact factorization (proved)

Let `M_0(U)` be the first square window `0<=m<=B,0<=k<=A`, and let
`M_1(U)` be the second window `B+1<=m<=2B+1,0<=k<=A`.  Normalize each at
the central fiber:

```text
F(U)=M_0(U)M_0(0)^(-1),
G(U)=M_1(U)M_1(0)^(-1).                              (4)
```

Put `c=B+1` and let

```text
D=diag(eta_j^c I_(A+1))_(0<=j<=B).                  (5)
```

Then

```text
F(U)=sum_(s=0)^A U^s H_s C^s
    =sum_(s=0)^A U^s/s! L^s C^s,                    (6)

G(U)=D(sum_(s=0)^A U^s H_s (C+cI)^s)D^(-1)
    =D(sum_(s=0)^A U^s/s! L^s (C+cI)^s)D^(-1).      (7)
```

**Proof.**  Since `partial_X` and `E` commute,

```text
(partial_X+U E)^r
 =sum_(s=0)^r binom(r,s)U^s E^s partial_X^(r-s).
```

After dividing the binomial expansion by `r!`, the order-`s` term is
`U^s/s!` times the divided `(r-s)` jet of `E^sP`.  Applying (1), those data
are `C^s VP`, while (3) selects the `(r-s)` jet.  This proves (6).

Every polynomial in the second window is uniquely `Y^c P` with
`P in P_(A,B)`.  Since

```text
E(Y^c P)=Y^c(E+c)P,
```

the raw second-window output has the additional left factor `D`.  Its
central fiber is `DV`, so right normalization contributes `D^(-1)` on the
data coordinates.  The same calculation therefore replaces `C` by `C+cI`
and conjugates by `D`, proving (7).

No commutativity between `L` and `C` is asserted.  In fact it generally
fails, which is why `F` is not simply `exp(ULC)` and does not obey a group
law.

## 3. The exact twisted two-window difference

The matrix `D` commutes with every `H_s` and with `L`.  Subtracting (6) from
(7) gives

```text
G(U)-F(U)
 =sum_(s=1)^A U^s/s! L^s
    (D(C+cI)^sD^(-1)-C^s).                           (8)
```

In particular,

```text
[U](G-F)=L(DCD^(-1)-C+cI).                           (9)
```

Thus every transfer still contains the universal lowering factor `L^s`, but
the first transfer is twisted by the color-diagonal conjugation.  It is not
equal to `cL` unless `C` commutes with `D`, which it generally does not.  The
twist is precisely where barycentric balancing and the two-window spectral
geometry enter.  Formula (8) is stronger than merely observing
`F(0)=G(0)=I`, but it does not remove the color problem.

## 4. Consequences and remaining theorem

### 4.1 The first twisted transfer is nondegenerate (proved)

Let `x_0,...,x_(c-1)` be any distinct nonzero nodes, let

```text
p(Z)=product_i(Z-x_i),
W=(x_i^m)_(i,m),
C_0=W diag(0,...,c-1) W^(-1),
D_0=diag(x_i^c),
Q_0=D_0 C_0 D_0^(-1)-C_0+cI.                        (10)
```

Then

```text
det Q_0
 = product_i p'(x_i)/(product_i x_i)^(c-1)
 = (-1)^(c(c-1)/2)
   product_(i<j)(x_j-x_i)^2/(product_i x_i)^(c-1).   (11)
```

In particular, `Q_0` is invertible.

To prove (11), work in `K=Q[Z]/(p)` with the canonical representatives of
degree below `c`.  Let `T` be multiplication by `Z^c`; in the value basis its
matrix is `D_0`, while the degree operator `E(Z^m)=mZ^m` has value matrix
`C_0`.  Hence `Q_0` is similar to

```text
TET^(-1)-E+cI.
```

For `0<=k<c`, divide

```text
Z^(c+k)=q_k(Z)p(Z)+r_k(Z),
```

where `q_k` is monic of degree `k`.  Multiplying the displayed operator on
the right by `T` and applying it to `Z^k` gives

```text
(c+k-E)r_k = q_k Zp'(Z) mod p.                       (12)
```

The change from `1,Z,...,Z^(c-1)` to `q_0,...,q_(c-1)` is unit triangular.
Thus the determinant of `Q_0T` equals the determinant of multiplication by
`Zp'(Z)` on `K`, namely `product_i x_i p'(x_i)`.  Since
`det T=product_i x_i^c`, (11) follows.

On the full divided-jet space, order the data by decreasing `X`-derivative.
The operator `C` is block triangular: `E=Y partial_Y` commutes with every
`partial_X^r`, and on each successive derivative quotient its diagonal block
is `C_0`.  The color diagonal `D` preserves this filtration and has block
`D_0` on every quotient.  Therefore

```text
det(DCD^(-1)-C+cI)=(det Q_0)^(A+1) != 0.             (13)
```

Combining (9) and (13), the coefficient `[U](G-F)=LQ` has rank `A(B+1)` and
maps onto every positive divided-jet layer.  Its only missing output is the
lowest layer `r=0`, the kernel/cokernel forced by `L` itself.  Thus the first
window difference is a genuine one-step control operator off the base layer;
the unresolved T1 recurrence is now a return-to-base-layer problem, not a
full-space invertibility problem.

The T1/T2 boundary problem can now be formulated entirely in terms of the
pair `(L,C)`:

```text
F_C(U)=sum U^s/s! L^s C^s,
D F_(C+cI)(U) D^(-1).                                (14)
```

The target theorem is a balanced right-inverse/controllability estimate for
the two-channel frame in (10).  Formula (8) isolates every additive shift as
`L^s` while retaining the exact diagonal color twist.  It does not yet prove
the `q<=floor(A/2)` bound, because `L` has a `(B+1)`-dimensional kernel and
the balanced size/rank of the twisted coefficients is still open.

A sufficient next lemma is:

```text
the finite boundary controllability matrix generated by
L^s(D(C+cI)^sD^(-1)-C^s)
has all constant targets in its image by horizon floor(A/2),
with a balanced right inverse of logarithmic height
O(A log A+A log(B+1)).                               (15)
```

Together with the one-time central-fiber conditioning already isolated in
`T2-LIFTED-GRAM-LEVERAGE.md`, (10) would close T1 and the remaining metric
part of T2 simultaneously.  Its integral saturation is still separate and
belongs to T3.

## 5. Reproducibility

`computations/two_window_jet_weyl_factorization.py` verifies (6)--(9),
(11), and (13) over
`Q` on a bounded grid.  The proof above is uniform; the script is a
regression check and also reports the commutator rank which prevents an
incorrect exponential simplification.
