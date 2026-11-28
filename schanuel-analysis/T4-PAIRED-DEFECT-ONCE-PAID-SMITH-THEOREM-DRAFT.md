# T4 paired-defect once-paid Smith theorem (draft)

Date: 2026-11-26

## 1. Scope and statement

This note concerns only the actual translated-relation subfamily

```text
M=2, E=3, R=B=1, q>=0.
```

Let `K_q` be the `6(q+1) x 2q` matrix whose columns, in the order
`(x^s z_0,x^s z_1)`, are the two local old-face relations translated over
`0<=s<q`.  Let `B_q^col` and `B_q^jet` be the complete adjacent colour and
jet tails.  Define their combined relation readout

```text
P_q = [B_q^col K_q; B_q^jet K_q].                    (1.1)
```

Then, in the relation-coordinate lattice `Z^(2q)`,

```text
row_Z(P_q)
 = direct_sum_(0<=s<q) (2 Z e_(s,0) + Z e_(s,1)).   (1.2)
```

Consequently the nonzero Smith factors of `P_q` are

```text
1 (q times), 2 (q times),                            (1.3)
```

and the exponent of `Z^(2q)/row_Z(P_q)` is exactly `2` for every `q>=1`.
This is an all-`q` theorem.  It is not inferred from a bounded Smith scan.

## 2. Four fixed convolution kernels

Order the four types of tail rows as

```text
colour r=0, colour r=1, jet j=0, jet j=1.
```

If `G_i(x)=sum_delta g_i(delta)x^delta`, the row of type `i` at target
level `t` has entry `g_i(t-s)` in the relation column translated by `s`.
Direct substitution of the two local relations into the production formula
gives the four row-vector polynomials

```text
G_0=(-2+4x,             -5+8x),
G_1=( 4-2x,             -2+8x^2),
G_2=( 2-4x+2x^2,         2-2x-x^2),
G_3=( 4-4x-2x^2,         2-4x+2x^2).                (2.1)
```

Every coefficient in the first component of every `G_i` is even.  Hence
every row of `P_q` has even `(s,0)` coordinates, proving

```text
row_Z(P_q) subseteq direct_sum_s(2 Z e_(s,0)+Z e_(s,1)). (2.2)
```

## 3. Explicit reverse inclusion

Put `G_i^vee(x)=x^2 G_i(x^(-1))`.  The following two identities hold in
the free module `Z[x]^2`:

```text
(-828-658x)G_0^vee +(  62+479x)G_1^vee
 +(-496-716x)G_2^vee+(-496-450x)G_3^vee = (2x^2,0), (3.1)

( 587+466x)G_0^vee +(-44-339x)G_1^vee
 +( 352+508x)G_2^vee+(352+318x)G_3^vee = (0,x^2).   (3.2)
```

These are literal coefficient identities; expansion proves them without
division or localization.  Under the row convention of Section 2,
multiplication by the constant and `x` coefficients means using tail rows
at levels `s` and `s+1`.  Therefore (3.1) gives `2e_(s,0)` and (3.2) gives
`e_(s,1)` for every `0<=s<q`.

The required rows exist even at `s=q-1`: all four actual tails contain the
level-`q` rows.  Thus no row outside the finite window and no asymptotic
stability assumption is used.  We obtain the reverse containment in (2.2),
which proves (1.2).

## 4. Smith consequence and interpretation

The quotient of the ambient relation-coordinate lattice by (1.2) is

```text
(Z/2Z)^q.                                             (4.1)
```

Its invariant factors are exactly (1.3), while its exponent is the single
constant `2`.  Thus stacking the two actual readouts changes the arithmetic
picture radically: the separate selected colour and jet minors have
determinants `24^q` and `(-4)^q`, but their combined row lattice pays only
one fixed 2-primary exponent, not a factor growing like `2^q` in the
exponent.

This does **not** mean that the existing `Z/3` owner absorbs the new class.
The theorem instead identifies an additional 2-primary owner that must be
placed and cancelled, or explicitly retained, on the same actual endpoint.

## 5. What remains open

This theorem does not construct the complete signed four-face complex.  It
does not prove compatibility with mode growth or Euler-order growth, an
integral same-object augmentation, returned-face cancellation, a weighted
Gram estimate, CRC-1, or Gate I.  It proves only the paired colour-plus-jet
row-lattice theorem on `M=2,E=3,R=B=1`.

## 6. Checker

Run

```text
python computations/t4_paired_defect_once_paid_smith.py
```

The checker first verifies the two polynomial identities and the parity
containment.  Its finite loop then verifies that the abstract identities
are embedded with the claimed labels in the actual production matrices and
regresses the Smith form for `0<=q<=8`.  The bounded loop is not the proof
of the all-`q` statement; equations (2.1)--(3.2) are.
