# T2 ProjectedCarry128: projective cancellation and state audit

Date: 2026-11-27

## 1. Outcome

The unbounded valuation

```text
nu(n)=6+v_2(192n^2+423n+233)
```

does not survive as a scalar denominator in the normalized graph dynamics.
The exceptional factor `q_-(e)=3e^2-9e+8` occurs in the common determinant
denominator of a regular transfer.  Multiplying a transfer by that
determinant does not change its projective graph action, so this occurrence
of `q_-` cancels identically, for every legal parameter and not merely on a
finite sample.

This cancellation does not prove fixed-precision closure.  On the legal
`B=205` block, the two vectors `H x_s,H x_t` are not a closed state, even at
infinite precision: two integral graph inputs can have exactly the same two
projections and different projected outputs.  Moreover, two complete graph
inputs equal modulo 128 can have different projected outputs modulo 128.

These are ambient graph-chart counterexamples anchored at an actual orbit
residue.  They do not refute a special recurrence that is defined only on
the one-parameter cap-generated orbit.  Such an actual-orbit recurrence has
not been constructed or proved.

## 2. Exact cancellation of the unbounded raw factor

Write a regular step as

```text
R=-L^(-1)C=-adj(L) C / det(L).
```

The established determinant formula contains

```text
det(R) = ... / (3e^2-9e+8) ... .
```

For any nonzero scalar `a`, split a transfer and an input frame as

```text
aR [16 I_4;H] = [aT;aU].
```

The normalized output is therefore

```text
16 (aU)(aT)^(-1)=16 U T^(-1).                       (2.1)
```

Thus the common `det(L)` denominator, including every power measured by
`nu(n)`, disappears from (2.1).  Equivalently, every regular step may be
replaced projectively by the fraction-free matrix `-adj(L)C`.

This statement has a precise limitation.  Near a high-valuation root of
`q_-`, the fraction-free adjugate can become singular modulo a high power of
two.  Its effect can reappear through the valuation of the new top block
`T`, whose inverse is used in (2.1).  Scalar cancellation alone supplies no
uniform bound for that normalization loss.

## 3. Exact failure of the two-projection state

Use the legal `B=205`, colors `71,...,102` product `P`, the actual boundary
graph `H_*`, and its residue `H=H_* mod 512`.  Put

```text
x_s=(2,14,1,0)^T,       x_t=(0,0,0,1)^T,
X=[x_s,x_t].
```

Let `F_P(H)=16 U T^(-1)` be the normalized graph image.  The selected output
modulo 128, flattened column by column, is

```text
F_P(H)X =
(64,0,96,0,64,64 ; 0,0,0,96,16,96) mod 128.         (3.1)
```

Now take the integral rank-one perturbation whose first row is

```text
(1,0,-2,0)
```

and whose other rows vanish.  Call it `K`.  It satisfies the exact identity

```text
KX=0.                                                (3.2)
```

Hence `H` and `H+K` have exactly the same proposed two-column input state,
not just the same residue.  Both normalized outputs are 2-adically integral,
but exact calculation gives

```text
F_P(H+K)X =
(64,0,96,0,64,64 ; 0,0,64,32,16,64) mod 128,        (3.3)
```

which differs from (3.1).  Therefore no transition defined on arbitrary
integral graph inputs can use only `(Hx_s,Hx_t)`, regardless of precision.

## 4. Exact failure of graph-mod-128 closure

Let `E=E_(1,2)` with zero-based indices.  The graphs `H` and `H+128E` are
equal modulo 128.  Nevertheless,

```text
F_P(H+128E)X =
(64,0,96,0,64,0 ; 0,0,0,96,16,96) mod 128,          (4.1)
```

so even the complete input graph modulo 128 does not determine these two
output projections modulo 128 on this legal block.  This does not conflict
with the earlier finite success modulo 32: the difference in (4.1) is 64
and hence vanishes modulo 32.

Consequently the finite observations that seven input bits give the good
five-bit readout cannot be upgraded to a seven-bit state transition.

## 5. Minimal-direction pressure at the actual chart

For the actual boundary graph, write

```text
T=16P_top,left + P_top,right H_*.
```

To compute the next values on `X`, the graph action needs the two inverse
directions `T^(-1)X`.  Exact arithmetic at `B=205` gives

```text
rank [X,T^(-1)X]=4,
v_2(det [X,T^(-1)X])=-2.                            (5.1)
```

Thus the first inverse-direction closure already spans the entire
four-dimensional top coordinate space.  In this chart, adding precisely the
directions required by one transition restores the full `6 x 4` graph; it
does not produce a smaller two-vector state.  The negative determinant
valuation also warns that two extra bits are lost when changing to this
direction basis.

## 6. Revised frontier

The proved scalar cancellation removes `nu(n)` as a raw denominator counter,
but the following stronger statement remains open:

```text
ActualOrbitProjectedCarry:
  exploit identities special to the cap-generated one-parameter orbit to
  propagate enough inverse-direction data, prove a uniform top-block
  normalization bound, and recover the GraphCarry64 readout modulo 32.
```

A proof cannot cite only the two fixed projections or the input graph modulo
128.  It must either retain the full inverse-direction closure, show a new
orbit-specific relation that reduces its rank, or prove that the extra
directions are erased after the complete `B -> B+64` cocycle.

## 7. Exact status

```text
RAW_QMINUS_VALUATION_CANCELS_PROJECTIVELY: PROVED
TWO_FIXED_PROJECTIONS_AMBIENTLY_CLOSED: REFUTED
GRAPH_MOD128_TO_PROJECTED_MOD128_CLOSED: REFUTED
B205_FIRST_INVERSE_DIRECTION_CLOSURE_RANK: 4
ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_PROVED
ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_REFUTED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_projectedcarry128_projective_cancellation.py
```

The checker verifies the exceptional determinant factor and scalar
projective identity, reconstructs the legal block and actual boundary
residue, checks both nonclosure certificates, and computes (5.1) exactly.
