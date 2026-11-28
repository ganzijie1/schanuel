# T2 GraphCarry64: exact 32-step carry-loss audit

Date: 2026-11-27

## 1. Outcome

`GraphCarry64` is neither proved nor refuted here.  This note proves a
strict obstruction to the proposed naked modulo-32 induction and locates
the missing information in higher 2-adic graph digits.

For one legal 32-step block of the distinguished residue class, two integral
graph inputs which are identical modulo 32 have integral outputs with
different GraphCarry target residues.  Thus neither the complete output
graph nor the two selected GraphCarry combinations are functions of the
input graph modulo 32.

The same block has no Smith-slope gap between its fourth and fifth slopes.
Consequently an ordinary nonarchimedean contraction theorem on
`Gr(4,10)` cannot erase the missing carry on this block.

These are exact counterexamples to two proof mechanisms.  They are not
counterexamples to the cap-generated orbit and therefore do not disprove
`GraphCarry64`.

## 2. The legal block

Use the exact regular transfer `R(c,e)` from the existing T2 chain.  In the
chain with `B=205`, take the 32 consecutive regular layers

```text
c=71,...,102,             e=2(B-c+1)=270,...,208.
```

Their ordered product is

```text
P=R(102,208) ... R(71,270).                           (2.1)
```

If `H` is an integral six-by-four matrix, represent its graph plane by

```text
V(H)=[16 I_4; H].                                     (2.2)
```

Whenever the top four-by-four block of `P V(H)` is invertible, define

```text
Phi(H)=16 (P V(H))_lower (P V(H))_top^(-1).           (2.3)
```

This is exactly the normalization used in `GraphCarry64`.

## 3. Exact failure of a modulo-32 graph state

Let `H_*` be the actual graph at the boundary immediately before color 71,
and let `H_0` be its entrywise 2-adic residue modulo 128 in
`{0,...,127}`.  Put

```text
H_1=H_0+32 E_(1,2),                                   (3.1)
```

where rows and columns are zero indexed.  Thus `H_0=H_1 mod 32`.

Exact rational evaluation of (2.3) proves that both outputs are 2-adically
integral.  Modulo 32, `Phi(H_0)` is

```text
[24  8  0  0]
[ 0  0  0  0]
[16 16  0  0]
[24  4 24  0]
[24  8  0 16]
[13 15 20  0].                                       (3.2)
```

It satisfies the two GraphCarry combinations

```text
x_s=(2,14,1,0)^T,       x_t=(0,0,0,1)^T,
Phi(H_0)x_s=0,
Phi(H_0)x_t=(0,0,0,0,16,0)^T             mod 32.     (3.3)
```

For `H_1`, the first selected combination instead has fifth lower
coordinate 16 modulo 32.  Explicitly,

```text
Phi(H_1)x_s=(0,0,0,0,0,16)^T             mod 32.     (3.4)
```

The `x_t` target is unchanged.  Equations (3.1)-(3.4) prove:

```text
H mod 32 does not determine Phi(H) mod 32;
H mod 32 does not determine the GraphCarry target mod 32.               (3.5)
```

This is stronger than the earlier raw-transfer fixed-modulus no-go: the
loss survives after the 32-step product and projective graph normalization.

For the actual lift, truncation modulo 32 gives the wrong selected target,
whereas truncation modulo 64 already gives the correct selected target on
this block.  The complete output graph modulo 32 needs the lift modulo 128.
These precision statements concern this exact block only; they are not a
uniform bound for an arbitrary number of blocks.

## 4. Smith slopes and the failed contraction route

Write the rational matrix `P` uniquely as a rational scalar times a
primitive integer matrix `N`.  The scalar has 2-adic valuation `-108`, and
the Smith valuations of `N` are

```text
0, 67, 104, 108, 108, 108, 110, 112, 161, 202.        (4.1)
```

Thus the normalized rational slopes are

```text
-108, -41, -4, 0, 0, 0, 2, 4, 53, 94.                (4.2)
```

In particular, the fourth and fifth slopes are equal.  A strict
`Gr(4,10)` contraction would require a positive gap between these two
slopes.  Hence the standard Smith-gap contraction does not apply to (2.1).
The multiplicity-three zero-slope sector is precisely where a valuation
carry state can survive.

This does not rule out a contraction after quotienting by a proved
invariant submodule.  No such quotient carrying the actual cap orbit is
constructed here.

## 5. Narrowed next theorem

A valid 64-step induction must retain more than `H mod 32`.  The smallest
currently justified target is:

```text
CarryQuotient64:
  construct an invariant quotient of the zero-slope multiplicity-three
  sector, together with its valuation counter, such that the two selected
  combinations descend modulo 32.                                     (5.1)
```

The counterexample (3.4) shows that simply discarding that sector is
invalid.  The Smith profile (4.2) shows why increasing a fixed residue
modulus without a valuation counter cannot supply a proof.

## 6. Exact status

```text
GRAPH_MOD32_32STEP_CLOSED: REFUTED
GRAPHCARRY_TARGET_MOD32_32STEP_CLOSED: REFUTED
STRICT_GR4_SMITH_CONTRACTION_ON_LEGAL_BLOCK: REFUTED
CARRY_QUOTIENT64: NOT_PROVED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_graphcarry64_carry_loss.py
```

The checker constructs the actual boundary graph and the legal 32-step
product from the source matrices, verifies the two exact lift
counterexamples, checks the precision thresholds stated above, and computes
the Smith valuations over the integers.
