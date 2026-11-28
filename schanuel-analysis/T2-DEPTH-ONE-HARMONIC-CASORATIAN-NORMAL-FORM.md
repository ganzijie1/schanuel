# T2 depth-one harmonic Casoratian normal form

Date: 2026-11-26

## 1. Result

This note identifies a minimal harmonic-sum normal form which explains why
the projective difference Casoratian can skip the tropical orders 23 and 24
and first become nonzero at order 25.

Under the explicit depth-one hypothesis in Section 2, exact rank arguments
give

```text
P_23(log B)=0,       P_24(log B)=0.                  (1)
```

An exact integer model satisfying the same weights and depth-one structure
has a nonzero next coefficient

```text
P_25=99421782016.                                   (2)
```

Thus order 25 is the first order *allowed* by the minimal model.  It is not
forced to vanish by the row weights or four-difference construction.

The missing theorem is that the actual growing product `F_B` has this
depth-one normal form with a uniform accumulated remainder.  Existing local
factor identities do not yet prove that assertion.

Current status:
`DEPTH-ONE MODEL FORCES P23=P24=0; ACTUAL NORMAL FORM OPEN`.

## 2. Conditional normal form

Use the `(0,1)` graph chart and write the eight graph columns as `c=0,...,7`.
Let

```text
q=(-2,-1,-1,-1,-1,-1,-1,-3).
```

The depth-one harmonic hypothesis is that, separately on each parity branch,

```text
A_B[0,c]=B^(q_c) [a_(0c)+b_(0c) H_n
                 +B^-1(c_(0c)+d_(0c)H_n)+O(B^-2 log B)],

A_B[1,c]=B^(q_c+2) [a_(1c)+b_(1c) H_n
                 +B^-1(c_(1c)+d_(1c)H_n)+O(B^-2 log B)],       (3)
```

where `n=(B-epsilon)/2`, `H_n=sum_(k=1)^n 1/k`, and the remainder admits four
step-two differences with the corresponding two extra inverse powers.

The hypothesis is stronger than a pointwise `O` estimate.  It requires a
symbol class stable under four differences.  Without that stability, an
oscillatory or parity-mismatched remainder can dominate the Casoratian.

## 3. Why a depth-one harmonic term is natural

For a first-order near-identity triangular recurrence

```text
u_(n+1)=(I+D/n+O(n^-2))u_n+(E/n+O(n^-2))v_n,        (4)
```

variation of constants produces the sum

```text
sum_(k<=n) 1/k=H_n=log n+gamma+1/(2n)+O(n^-2).       (5)
```

One passage through an off-diagonal extension therefore gives coefficients
linear in `H_n`.  The fixed `2+2+2+2` kernel flag has a star-shaped first row:
the three quotient blocks feed the hyperbolic block, with no cascade among
the quotient blocks in that fixed colour-frozen flag.  This makes (3) the
minimal harmonic model suggested by the existing structure.

It is not yet a derivation for the actual `F_B`.  The full ambient chain has
moving colour, bidirectional quotient/kernel leakage, the top shear, and a
growing number of factors.  Those mechanisms can create nested sums unless a
joint normal-form theorem removes them.

## 4. Structural disappearance of order 23

The six middle graph columns have the same base power `q_c=-1`.  At leading
order, each of their difference columns is a linear combination of only four
universal eight-vectors:

```text
row 0 coefficient 1,       row 0 coefficient H_n,
row 1 coefficient 1,       row 1 coefficient H_n.   (6)
```

The two edge columns `q=-2,-3` can add at most one dimension each.  Therefore
the leading order-23 coefficient matrix satisfies

```text
rank M_23 <= 4+1+1=6.                                (7)
```

Its determinant vanishes identically for arbitrary coefficients in (3).
This proves the first equality in (1), conditional only on the stated normal
form.

## 5. Structural disappearance of order 24

The first `B^-1` correction supplies one additional perturbation column in
any term linear in that correction.  Starting from (7), replacing a single
column can increase rank by at most one.  Hence every coefficient containing
exactly one first correction still has rank at most seven:

```text
rank[M_23 M_24] <= 7,                                (8)
```

in the determinant-expansion sense that every order-24 mixed minor vanishes.
Thus `P_24=0`.

At second perturbative order, two replaced columns can raise rank six to
eight.  No rank argument forces the order-25 coefficient to vanish.

## 6. Exact minimal-model witness

The checker chooses fixed integer coefficients `a,b,c,d` in (3), applies the
exact leading difference operator

```text
2^k (d/dX+p)(d/dX+p-1)...(d/dX+p-k+1),              (9)
```

with formal `X=log B`, and forms

```text
det(M_23+epsilon M_24).
```

Exact integer arithmetic gives

```text
rank M_23=6,
[epsilon^0] det=0,
[epsilon^1] det=0,
[epsilon^2] det=99421782016 != 0.                   (10)
```

This witness is not fitted to the actual T2 samples.  It proves only the
sharpness of the structural rank bounds: the minimal depth-one model permits
a nonzero order-25 coefficient of either sign after changing coefficients.
Consequently the observed parity signs require actual endpoint amplitudes;
they do not follow from weights alone.

## 7. Exact boundary: depth-two leading logs

If a leading coefficient may contain `H_n^2`, the six middle columns have
three coefficient functions `1,H_n,H_n^2` in each graph row.  The corresponding
universal span has dimension six rather than four.  Together with the two
edge columns, rank eight is possible already at tropical order 23.

Therefore (1) cannot be claimed merely from polynomial growth or a generic
polyhomogeneous expansion.  One must prove that depth-two leading harmonic
terms are absent, or prove separate coefficient identities that cancel their
order-23 exterior contribution.

This is the precise counterexample boundary of the minimal model.

## 8. Required accumulated-remainder theorem

A sufficient theorem for the actual product is:

```text
DepthOneJointNormalForm:
  On each parity branch, there are fixed matrices a,b,c,d such that (3)
  holds entrywise, the (0,1) chart minor is nonzero, and for k=0,...,4,

  Delta^k R_B = Delta^k R_B^(truncated)
                + O(B^(q_row-column-2-k) log^M B),

  with explicit constants uniform for B>=B_0.       (11)
```

The proof must control the whole growing product, not multiply local
`O(B^-2)` errors naively.  A viable route is discrete variation of constants
in a joint mode-colour flag, followed by summation of absolutely convergent
remainders and explicit evaluation of the unique resonant `1/n` channel.

Once (11) is available, Sections 4--5 remove orders 23 and 24.  One then
computes the actual order-25 exterior coefficient from `a,b,c,d`, proves its
two parity values nonzero, and bounds the remainder by less than half its
magnitude.  Existing modular certificates cover the remaining finite range.

## 9. Evidence boundary

Proved conditionally and symbolically:

```text
depth-one rank bounds (7)--(8);
P23=P24=0 under (3);
sharpness through the exact nonzero order-25 witness (10);
failure of the rank proof when H_n^2 is admitted at leading order.
```

Not proved for the actual T2 product:

```text
the depth-one normal form (3) or accumulated remainder (11);
absence of nested harmonic sums;
the actual order-25 constants or their parity signs;
eventual chart legality, Casoratian nonvanishing, or central rank.
```

## 10. Reproduction

Run

```text
python computations/check_t2_depth_one_harmonic_casoratian.py
```
