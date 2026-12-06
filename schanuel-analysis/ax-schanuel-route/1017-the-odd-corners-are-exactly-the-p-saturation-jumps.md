# The odd corners are exactly the `P`-saturation jumps

Status: theorem for the filtered one-chart Ferrers cokernel on every finite
truncation.  The unique survivor in every `H` layer does not mean that every
layer contributes a new tail generator.  The invariant that detects a new
tail is the jump in the diagonal `P`-index of the baseline-to-survivor
change of basis, and that jump occurs exactly at `H=3k+1`.

## 1. Baseline and survivor bases

Let `M_L` be the cokernel of the augmented finite Ferrers edge map of Notes
1015--1016.  Write

```text
B_H=[G_(0,H)]                                    (1.1)
```

for the baseline class.  Let `U_H` be the survivor selected by the unit
matching:

```text
U_H=[G_(u(H),H)],
u(H)=min(H-1-2 floor((H-1)/3),L-1)               (1.2)
```

for `H>=4`, with the low-layer representatives of Note 1015 for `H<=3`.

The same-layer elimination in Note 1015 gives

```text
B_H = epsilon_H P^A(H) U_H
      + sum_(J<H) Q_(H,J) U_J,                   (1.3)

A(H)=min(floor((H-1)/3),L-1),                   (1.4)
```

where `epsilon_H` is a unit sign and `Q_(H,J)` lies in the Weyl ring.  The
lower-layer terms in (1.3) are exactly the finite descending paths in the
Schur inverse of Note 1016.

## 2. Why the diagonal exponent is invariant

Filter `M_L` by the layer order:

```text
F_H M_L=<U_0,...,U_H>_W.                         (2.1)
```

The lower-layer Weyl perturbation strictly decreases `H`, so it changes
only the coefficients `Q_(H,J)` in (1.3).  On the successive quotient

```text
F_H M_L/F_(H-1) M_L ~= W U_H                    (2.2)
```

the baseline map is multiplication by

```text
epsilon_H P^A(H).                                (2.3)
```

Thus `A(H)` is not an artifact of a chosen Gaussian-elimination path.  It
is the exact `P`-index of the baseline lattice in the layer-associated
graded cokernel.  No `P` is inverted in this statement.

## 3. Saturation jumps

Before the right cap, put `A(0)=A(1)=A(2)=A(3)=0`.  For `H>=4`,

```text
A(H)-A(H-1)
 =1,  if H=3k+1 for some k>=1,
 =0,  otherwise.                                 (3.1)
```

At such a jump,

```text
H=3k+1,       u(H)=k,                            (3.2)
```

so the selected representative is precisely the Ferrers branch-change
corner `(c,H)=(k,3k+1)` of Note 1013.  Its boundary label and annihilator
exponent are

```text
b=2k-1,       r=2k+1,                            (3.3)
```

the uniform odd tail of Note 1012.

For the following two layers,

```text
H=3k+2,3k+3,       A(H)=k,                       (3.4)
```

so their survivors merely carry the already acquired `P^k` saturation
depth.  They are propagation representatives, not additional saturation
jumps.  This is the precise filtered meaning of the `4,2` corner pattern.

At `A(H)=L-1` the exponent stops increasing.  Those wall and capped states
are terminal-boundary data; (3.1) deliberately makes no claim that they
vanish.  Their attachment to the Macaulay source is the next global step.

## 4. Reflection and the two extra odd classes

Reflection supplies an upper chart with the same diagonal exponent.  Hence
each interior jump (3.1) occurs twice, once in each chart.  In the
frequency-grid quotient-pair module of Note 1009 these are the two pure
degree-one components with the common reflected carrier.  The exterior
degree-two ambiguity identifies their overlap but does not remove either
associated-graded jump.

Consequently the statement proved here is exactly the chart part of the
alternating profile:

```text
two persistent baseline chart strands,
plus two reflected saturation jumps at each odd tail,
plus no new jump in the two intervening propagation layers.   (4.1)
```

This is a filtered statement.  Surjectivity onto the full actual Hermite
relation module still requires the global comparison with `Q_T` and the
amplitude/terminal factors; it is not inferred from the corner count.

## 5. Exact check

Run

```text
python tools/check-ferrers-saturation-jumps.py
```

The checker verifies the closed survivor and exponent formulas, all jump
locations before the wall, the odd boundary labels, and constancy after the
right cap for `2<=L<=40` and `0<=H<=12L`.
