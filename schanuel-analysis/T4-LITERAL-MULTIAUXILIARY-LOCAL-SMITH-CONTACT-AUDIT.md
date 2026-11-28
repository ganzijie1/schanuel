# Literal T4 multiauxiliary local Smith/contact audit

Date: 2026-11-28

## 0. Verdict

The actual labelled T4 endpoint gives a decisive negative answer for the
most direct version of `RoyShortSpaceBoundedContactLength`.

After the split four-face bulk is removed integrally, the endpoint for a
rank-`r` auxiliary packet `X` is exactly the conormal-production matrix

```text
g_x Phi_q X,                                             (0.1)
```

where `g_x` is the content of the six evaluated conormal coefficients.  If
`p|g_x` and `Phi_q X` has rank `r` modulo `p`, then

```text
residual corank = r,
local Smith length = r v_p(g_x),
first nonzero Bockstein page = v_p(g_x).                 (0.2)
```

Thus horizontal concatenation into the one literal production target does
not pay the contact once.  It pays once for every surviving auxiliary
direction.  At the actual point `(U,V,W)=(3,9,27)`, the full `q`-window has
3-primary length `4q+6`; at point `x=9` the length doubles.  This is an exact
actual-matrix obstruction, not a block-diagonal toy model.

It does not rule out a more refined theorem after primitive saturation,
division by the fixed conormal content, or projection to a genuine
codimension-one joint contact target.  Such a repair must be a based
same-object comparison preserving the Roy analytic determinant and the T2
metric.  The present literal endpoint does not supply it.

```text
LITERAL_FOUR_FACE_REDUCTION:                         PROVED
ACTUAL_Q_WINDOW_3_LENGTH:                            4q+6
MULTIAUXILIARY_RESIDUAL_CORANK_AT_P_DIVIDES_G:       r
MULTIAUXILIARY_LOCAL_LENGTH:                         e*r
UNNORMALIZED_LITERAL_HORIZONTAL_ONCE_PAID:           FALSE
PRIMITIVE_SATURATED_REPAIR:                          OPEN
ACTUAL_ROY_SHORT_SPACE_AFTER_SATURATION:              OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Integral reduction of the literal total endpoint

Let

```text
d_K:K_1=Z^12 -> K_0=Z^9
```

be the degree-one differential of the complete signed four-face complex.
Its Smith factors are eight ones and its cokernel is the primitive constant
coordinate `Z`.  Hence there are integral bases in which

```text
d_K = diag(I_8,0).                                    (1.1)
```

For any based integer map `d_A:A_1->A_0`, the degree-one total differential
is

```text
D_1=[d_K tensor I_(A_0) | I_(K_0) tensor d_A].        (1.2)
```

Applying the bases from (1.1) and eliminating the eight unit copies gives

```text
D_1 ~ I_(8 rank A_0) direct_sum d_A                  (1.3)
coker D_1 = coker d_A.                                (1.4)
```

This is an integral equivalence, so it preserves every local Smith length,
residual corank and Bockstein page.  It explains the already computed
`q=2` endpoint list

```text
1^128, 3^13, 6:
128=8*16, and (3^13,6)=SNF(3 Phi_2).                  (1.5)
```

## 2. Reduction of six conormal roles

At the quotient point `(U,V,W)=(x,x^2,x^3)`, the six degree-one conormal
coefficients are

```text
c_x=(x^2-2x,-x^2,0,0,-(x^2-2x),x^2).                 (2.1)
```

Their content is

```text
g_x=gcd(c_x)=|x| gcd(|x|,2).                          (2.2)
```

Let `X:Z^r->Z^(6(q+1))` select `r` auxiliary directions and put
`P=Phi_q X`.  Giving every selected direction all six conormal roles makes
the relation endpoint

```text
d_A=P (I_r tensor c_x):Z^(6r)->Z^m.                   (2.3)
```

Bezout completion of the primitive row `c_x/g_x` is unimodular.  Therefore

```text
d_A ~ [g_x P | 0],                                   (2.4)
```

and (1.3) reduces the full literal T4 endpoint to `g_x P` plus unit and zero
summands.  No determinant estimate is used here.

## 3. Local Smith and Bockstein theorem

Fix a prime `p`, set `e=v_p(g_x)>0`, and assume `P mod p` has column rank
`r`.  Every nonzero Smith invariant of `P` is a `p`-adic unit.  Scalar
multiplication by `g_x` shifts all `r` local Smith exponents from zero to
`e`.  Consequently

```text
length_Zp((coker(g_x P))_tors)=e r.                   (3.1)
```

Modulo `p`, the returned matrix is zero, while its rational rank is `r`.
Thus its residual corank is `r`, not `O(1)`.  Moreover

```text
p^(-j) g_x P =0 mod p       for 0<=j<e,
p^(-e) g_x P has rank r mod p.                        (3.2)
```

So the first nonzero divided Bockstein is exactly page `e`, and it returns
all `r` directions simultaneously.  A bounded Bockstein depth does not
help: even at depth one the torsion length is `r`.

## 4. Exact literal production windows

For the production parameters used by the actual endpoint,

```text
modes=2, Euler orders=3, ordinary order=1, colours=1,
```

the checker verifies for every `0<=q<=6`

```text
Phi_q shape = (4q+8) by (6q+6),
rank Phi_q = 4q+6,
SNF(Phi_q)=1^(4q+5),2.                                (4.1)
```

At odd primes, and in particular at `p=3`, the whole production image is
primitive.  Equations (2.4)--(3.1) therefore give at `x=3`

```text
SNF(3 Phi_q)=3^(4q+5),6,
ell_3 coker(3 Phi_q)=4q+6.                            (4.2)
```

For `q=2`, (4.2) recovers the fourteen positive 3-adic factors in the
published `144 x 1164` literal endpoint.  It also proves the all-audited-`q`
growth without constructing those large totalized matrices.

The checker additionally selects, for every `0<=q<=4`, modularly independent
auxiliary packets and verifies every prefix `1<=r<=rank_p(Phi_q)` at

```text
x=3, p=3: e=1;       x=9, p=3: e=2;
x=4, p=2: e=3;       x=8, p=2: e=4.                  (4.3)
```

The observed and proved local lengths are respectively `r,2r,3r,4r`; the
residual corank is always `r`, and the first nonzero Bockstein is precisely
the displayed page.

## 5. Consequence for the proposed bounded-contact theorem

The direct literal statement

```text
length_p(actual T4 endpoint restricted to an r-plane)<=C_p
```

with `C_p` independent of `r` is false before primitive normalization.  The
failure is structural: the conormal content multiplies the entire surviving
production image, so the contact fiber has corank `r`.  More independent Roy
vectors make this local defect larger.

Any viable replacement must perform at least one of the following on the
same determinant object:

1. saturate the conormal image and prove that division by `g_x^r` is exactly
   compensated in the archimedean Roy/T2 metric;
2. map the selected exterior to a joint contact target whose reduction loses
   only bounded rank, rather than to `g_x` times an `r`-dimensional image;
3. prove an averaged theorem after removing fixed relation-content owners,
   with the removed finite factor retained exactly once in the global
   product formula.

Merely bounding the Bockstein page, sharing `Phi_q`, or horizontally
concatenating the auxiliary columns cannot do this.  The next useful target
is therefore a `PrimitiveSaturatedRoyContactComparison`, not the unqualified
`RoyShortSpaceBoundedContactLength` previously proposed.

## 6. Reproduction

Run

```powershell
python computations/check_t4_literal_multiauxiliary_local_smith_contact.py
```

The checker uses only the reduced production matrices.  It verifies the
four-face primitive split, exact Smith lists, all stated local lengths,
residual coranks and Bockstein depths, and emits

```text
PASS: literal T4 multiauxiliary local Smith/contact audit
```
