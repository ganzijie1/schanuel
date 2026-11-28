# Kummer/CommonRoy adaptive-rank factorization

Date: 2026-11-27

## 1. Verdict

Let `W_Z=Z^10` be the coefficient lattice of the ten active CommonRoy Walsh
characters and let

```text
kappa: W_2=W_Z/2W_Z -> V_K                         (1.1)
```

send a parity vector of character labels to the corresponding product of
Kummer square classes.  Put `r_K=rank_F2(kappa)`.

There are three materially different factorization questions.

```text
ARBITRARY-RANK COEFFICIENT BASIS SPLIT             ALWAYS, SMITH COST 1
FIXED WALSH-EIGENLINE ADAPTATION                   CONDITIONAL
STRICT METRIC-ORTHOGONAL ADAPTATION                CONDITIONAL
RANK-ONLY UNIVERSAL ADAPTIVE WINDOW                NO-GO
THETA GAIN / SCHANUEL                              NOT CLAIMED
```

Every `kappa` has an adapted mod-two basis, and that basis lifts to a
unimodular integral basis.  This separates a rank-`r_K` section from
`ker(kappa)` without any Smith or index cost.

That statement does **not** produce a strict CommonRoy window.  The fixed
Walsh lines are ten distinct character eigenspaces, so their only stable
subspaces are sums of subsets of those lines.  Dependent nonzero Kummer
labels cannot be replaced by label-zero eigenlines inside the existing
window.  Moreover the actual CommonRoy metric imposes an independent
orthogonality condition; two rank-one label maps already give opposite
answers.  Hence `r_K` alone cannot determine a same-object rank-adaptive
window.

## 2. The actual finite object

The existing finite model has ten distinct order-two characters

```text
Phi_1,...,Phi_10 : G=(Z/4 x Z/2)^5 -> {+1,-1}.      (2.1)
```

They form a basis of the full order-two character group.  Their Walsh
vectors are pairwise orthogonal and have squared norm

```text
N=|G|=32768=2^15.                                   (2.2)
```

The primitive CommonRoy coefficient map is

```text
R: Z^12 -> W_Z,
Smith(R)=(1,...,1)  (ten entries),
ker(R)=<e_0+e_9,e_1+e_10>.                          (2.3)
```

Its positive integral metric is

```text
M = diag-by-block(
 [2 1 1]          [3 1 1 0]          [2 1 1]
 [1 3 3],         [1 3 3 5],         [1 4 3] ),    (2.4)
 [1 3 5]          [1 3 5 5]          [1 3 5]
                  [0 5 5 10]
```

where the blocks use coordinates `(0,1,2)`, `(3,4,5,9)` and `(6,7,8)`.
It satisfies

```text
det M=1900,
Smith(M)=(1^8,10,190),
rank_F2(M mod 2)=8,
dim rad(M mod 2)=2.                                  (2.5)
```

The coupled comparison identity is `R^T M R` on this same coefficient
lattice.  Any adaptation must say whether it changes only coordinates,
changes the character window, or changes the metric owner.

## 3. Arbitrary-rank based decomposition

### Theorem 3.1

For every linear map (1.1) of rank `r`, there is a matrix

```text
P_bar in GL_10(F_2)                                 (3.1)
```

such that, after choosing a basis of `V_K`,

```text
kappa P_bar = [ I_r  0 ].                           (3.2)
```

Moreover `P_bar` lifts to `P in GL_10(Z)`.  If the columns of `P` are split
as `P=[P_K P_0]`, then

```text
W_Z = L_K direct_sum L_0,
L_K=P_K Z^r,
L_0=P_0 Z^(10-r),
L_0 mod 2 = ker(kappa),                              (3.3)
```

and `kappa` restricts to an isomorphism from `L_K mod 2` to `V_K`.

In the new coordinates,

```text
R_P=P^(-1)R,
M_P=P^T M P,
R_P^T M_P R_P=R^T M R.                              (3.4)
```

The exact costs are

```text
Smith(P)=(1^10),
Smith(R_P)=(1^10),
Smith(M_P)=Smith(M),
index [W_Z:L_K+L_0]=1.                               (3.5)
```

#### Proof

Choose `r` domain vectors whose images form a basis of `im(kappa)`, then
append a basis of `ker(kappa)`.  These ten vectors form `P_bar` and give
(3.2).  Gaussian elimination writes every element of `GL_10(F_2)` as a
product of row swaps and transvections.  The same operations, with an
integer row addition and its integer inverse, lift the product to
`GL_10(Z)`.  Equations (3.3)--(3.5) follow from unimodularity and congruence.

This theorem is an integral coefficient factorization.  Its new basis
vectors can be sums of distinct character vectors and therefore need not be
character eigenlines.

## 4. Fixed-eigenline factorization

Write `q_j=kappa(e_j) in V_K` for the square-class label of `Phi_j`.

### Theorem 4.1

There is a decomposition

```text
W_Q = W_label direct_sum W_metric                       (4.1)
```

such that

1. both subspaces are stable under the actual group `G`;
2. `dim W_label=r_K` and `kappa` is injective on its character labels;
3. every character line in `W_metric` has zero Kummer label;

if and only if

```text
exactly r_K of the q_j are nonzero, and those q_j are independent. (4.2)
```

#### Proof

The ten characters in (2.1) are distinct.  Over characteristic zero, the
group algebra is semisimple and every stable subspace of their direct sum is
a sum of a subset of the ten eigenspaces.  Thus every line put in
`W_metric` must already have zero label, while the selected nonzero lines
must be independent.  This proves necessity and sufficiency.

For example,

```text
kappa(e_1)=kappa(e_2)!=0,
kappa(e_j)=0 for j not in {1,2}                     (4.3)
```

has rank one but violates (4.2).  The based decomposition uses
`e_1` and the label-zero combination `e_1+e_2`; the corresponding vector
`Phi_1+Phi_2` is not an eigenvector.

One may instead use the product character `Phi_1 Phi_2`, whose exponent is
`e_1+e_2`.  It is a genuine zero-labelled character, but it is distinct from
all ten `Phi_j` and hence orthogonal to their rational span.  Thus it creates
a **new** PeriodFinite window rather than a new basis of the old one.

More generally, an adapted `GL_10(F_2)` basis of character exponents gives
ten new product characters and an orthogonal rank-adaptive finite window.
It remains inside the existing ten-dimensional Walsh span only when the
basis change is a permutation.  Changing to the new window also changes the
tailored period metric `H_s`, and no current theorem identifies that changed
metric with the original CommonRoy same object.

## 5. Strict metric separation

Let

```text
bar M=M mod 2,
K_0=ker(kappa),
K_0^perp={u in W_2 : u^T bar M k=0 for every k in K_0}. (5.1)
```

### Theorem 5.1: mod-two criterion

There is a decomposition

```text
W_2=U direct_sum K_0,
kappa|_U:U -> V_K is an isomorphism,
U perpendicular K_0                                  (5.2)
```

if and only if

```text
rank(kappa restricted to K_0^perp)=r_K.              (5.3)
```

#### Proof

If (5.2) holds, `U` is contained in `K_0^perp` and its image has rank `r_K`,
so (5.3) follows.  Conversely, choose in `K_0^perp` preimages of a basis of
`V_K`.  Their span `U` maps isomorphically to `V_K`, hence meets `K_0`
trivially and has the complementary dimension.

For the actual metric (2.4), the rank-one maps

```text
kappa_good(x)=x_0,
kappa_bad(x)=x_1+x_2                               (5.4)
```

have the same `r_K=1`, but the first satisfies (5.3) and the second does not.
This is an exact rank-one no-go for every rule depending only on `r_K`.

### Theorem 5.2: integral criterion

A strict integral orthogonal factorization exists if and only if there is a
primitive rank-`r_K` lattice `L_K` such that

```text
W_Z = L_K direct_sum (L_K^perp_M intersect W_Z),
kappa:(L_K/2L_K) -> V_K is an isomorphism,
(L_K^perp_M intersect W_Z) mod 2 = ker(kappa).       (5.5)
```

Equivalently, there is `P=[P_K P_0] in GL_10(Z)` with

```text
kappa(P mod 2)=[C 0],       C in GL_r(F_2),
P_K^T M P_0=0.                                      (5.6)
```

Condition (5.3) is necessary for (5.5), but need not be sufficient: lifting
an orthogonal splitting from `F_2` to an exact integral orthogonal splitting
is an additional arithmetic representation problem.

## 6. Smith and denominator costs

### 6.1 Based split

The arbitrary-rank based split of Section 3 has exact Smith/index cost one.
It does not diagonalize the metric.

### 6.2 Rational orthogonalization

For any adapted integral basis `P=[K C]`, write

```text
P^T M P = [ A  B  ],       A=K^T M K.
            [B^T D]                                      (6.1)
```

Since `M` is positive definite, `A` is invertible.  The unique graph over
the chosen complement that is orthogonal to `K` is

```text
C_perp=C-K A^(-1)B,                                    (6.2)
```

with metric `D-B^T A^(-1)B`.  Put

```text
d(P)=lcd(A^(-1)B).                                    (6.3)
```

Then `d(P) C_perp` is integral and

```text
[ W_Z : K Z^r + d(P) C_perp Z^(10-r) ] = d(P)^(10-r). (6.4)
```

Equation (6.4) is the exact index of this uniformly cleared construction;
columnwise saturation may reduce the cost.  The Smith form of `A` bounds
the denominator, but cancellations with `B` decide the exact value (6.3).

The cost is not a function of rank.  For the two rank-one coordinate
sections `K=e_0` and `K=e_1`, the checker obtains

```text
e_0: A=[2], d(P)=2, cleared index=2^9=512;
e_1: A=[3], d(P)=3, cleared index=3^9=19683.          (6.5)
```

Nor is (6.2) automatically label-pure.  In the adapted coordinates, its
Kummer label is the reduction of `-A^(-1)B`; retaining the same mod-two
kernel requires this correction to be 2-adically integral and even.  An
even denominator or an odd correction breaks that identification.

### 6.3 Walsh character projectors

For `r` independent order-two characters, all `2^r` sign patterns occur.
The numerator content of the sum of their rank-one projectors is therefore
one for odd `r` and two for even nonzero `r`.  The exact standard projection
denominator is

```text
1                         if r=0,
32768=2^15                if r is odd,
16384=2^14                if r>0 is even.            (6.6)
```

This is a character-line normalization cost, separate from the Smith-one
coefficient basis change and from the metric cost (6.3).  For arbitrary
integer combinations of Walsh vectors, an additional Gram inverse
`(K^T K)^(-1)` appears, so even (6.6) ceases to depend only on `r`.

## 7. Necessary and sufficient conditions summary

| Requested structure | Necessary and sufficient condition |
|---|---|
| coefficient basis split | only `rank(kappa)=r_K`; always exists |
| fixed Walsh-eigenline split | exactly `r_K` original labels are nonzero and independent |
| mod-two metric split | `rank(kappa|_(ker kappa)^perp)=r_K` |
| integral metric split | primitive lattice condition (5.5), equivalently (5.6) |
| new product-character window | always exists finitely after an adapted exponent basis |
| same existing CommonRoy object after replacement | only proved for permutations; otherwise open |

Thus a rank-adaptive finite character model can always be manufactured in
the full PeriodFinite character space.  A rank-adaptive **existing
CommonRoy** window cannot be manufactured from `r_K` alone.

## 8. Consequence for the Kummer provider

The Kummer packet from
`KUMMER-1MOTIVE-SCHANUEL-THETA-PROVIDER-AUDIT.md` may attach a concrete map
`kappa` to the ten labels.  Before using the finite CommonRoy comparison it
must choose one of the following honest routes:

1. keep the current character lines and prove condition (4.2), then separately
   prove (5.5) if strict metric separation is required;
2. use the always-available coefficient split, retain all cross-Gram terms,
   and carry the non-eigenline descent explicitly;
3. replace the window by adapted product characters and construct a new
   same-object metric, lowering action and return map.

No route currently supplies a Dwork phase, factorial divisibility, analytic
Rallis identity, theta gain or Schanuel conclusion.

## 9. Reproduction

Run

```text
python computations/check_kummer_commonroy_adaptive_rank_factorization.py
```

The checker reconstructs the actual `R` and `M`, proves the Smith and mod-two
invariants, constructs unimodular adapted bases for every rank `0,...,10`,
checks the good/bad rank-one metric pair, verifies the eigenline obstruction,
and computes (6.5)--(6.6).  It does not enumerate the 32768-state period
space.
