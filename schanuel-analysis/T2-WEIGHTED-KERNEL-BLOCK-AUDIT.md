# T2 weighted eight-dimensional kernel block

Date: 2026-11-25

## 1. Setup and calibration

Let `Q` be the fixed two-dimensional quotient map and choose the fixed basis
`K` of `ker Q` by taking coordinates

```text
(1,2,3,5,6,7,8,9)
```

as free coordinates.  Thus the first three basis columns have coordinate
zero equal to `-1`, and columns four through six have coordinate four equal
to `-3/4,-1/2,-1/4`; the remaining free coordinate is one in each column.
The free-row extraction `E` satisfies

```text
QK=0,                 EK=I_8.                         (1)
```

Write the corrected generalized pencil as

```text
A_e=Delta_(e-2) S_(e-2),
B_e=Delta_(e-1) S_e.
```

The kernel action is computed by the eight-right-hand-side solve

```text
A_e X_e=B_e K,        N_e=E X_e.                      (2)
```

No generic symbolic `10 x 10` transfer inverse is formed.  A common-denominator
DomainMatrix solve gives numerator degree at most `15` and denominator degree
`13`.  At `(j,e)=(2,6),(3,8),(5,12)`, (2) agrees exactly with the kernel block
extracted independently from the raw `20 x 20` local transfer after undoing
the color gauge.

Use the proposed weights

```text
p=(2,0,2,3,3,3,2,3),
D_e=diag(e^p),
Nhat_e=D_(e-2)^(-1) N_e D_e.                         (3)
```

All statements below concern this fixed `K` basis and this exact weighting.

## 2. Exact expansion at infinity

Entrywise degree comparison in the common rational solution gives

```text
Nhat_e=e A_1+A_0+O(e^(-1)).                          (4)
```

The occurring entry orders are exactly `-2,0,1`.  The leading matrix has

```text
rank A_1=2,              A_1^2=0.                    (5)
```

It has a useful rank-one decomposition

```text
A_1=U+V,

U=u_+ v_+^T,
u_+=(0,1/2,0,0,0,0,0,0)^T,
v_+=(0,0,0,1,2,-1,0,4)^T,

V=u_- v_-^T,
u_-=(-39/4,0,13/4,39/4,-39/4,13/4,13/4,13/4)^T,
v_-=(0,0,0,1,22/13,23/13,12/13,-8/13)^T.            (6)
```

Every product among `U,V` is zero.  In particular the `O(e)` term is a
two-direction nilpotent shear, not an expanding eigenvalue.  Nevertheless,
(4) proves that the proposed weighting does **not** give `I+O(1/e)` and does
not give a finite fixed limit.

## 3. Exterior singular growth

Taking the exterior square of (4),

```text
wedge^2 Nhat_e=e^2 wedge^2 A_1+O(e).                 (7)
```

The leading exterior matrix has rank one and

```text
||wedge^2 A_1||_F^2=59241/4.
```

For a rank-one matrix its Frobenius and operator norms agree.  Therefore

```text
||wedge^2 Nhat_e||_2/e^2
 -> 7 sqrt(1209)/2.                                  (8)
```

Equivalently, the two largest singular values of `Nhat_e` are both linear
in `e`, and their product has the exact leading constant in (8).  Thus the
raw weighted kernel metric charges `2 log e+O(1)` in one exterior step.  It
does not supply the desired harmonic `O(1/e)` local slope.

This is compatible with bounded spectral roots: a growing nilpotent shear
can have bounded eigenvalues.  It is precisely why eigenvalue control alone
is insufficient for the Grassmann potential.

There is also no fixed positive-definite conformal form for (3).  Indeed,
`det Nhat_e -> 1`, while (8) is unbounded.  If
`Nhat_e^T G Nhat_e=mu_e G` for one fixed positive-definite `G`, the determinant
would keep `mu_e` bounded and the `G`-operator norm would be bounded, contrary
to (8).  This argument does not exclude an indefinite form.

## 4. Two-step cancellation is incomplete

Since `A_1^2=0`, the quadratic term cancels in adjacent steps, but

```text
Nhat_(e-2) Nhat_e
 =e(A_1 A_0+A_0 A_1)+O(1).                           (9)
```

The coefficient in (9) is nonzero, has rank two, and squares to zero.
Therefore the two-step block is still `Theta(e)` in operator coordinates.
Nilpotence removes the naive `e^2` vector term but does not by itself prove
an amortized harmonic bound.

## 5. Bounded shear-normal-form attempt

The leading shear splits under `A_0` as

```text
A_0 U=U,               A_0 V=-5V.                   (10)
```

Consequently the leading cohomological equations have an explicit quadratic
solution.  Put

```text
s(e)=-e(e+2)/4,        t(e)=e(e+2)/20,
S_e=I+s(e)U+t(e)V.                                    (11)
```

Because all products among `U,V` vanish, `S_e` is unipotent and its inverse
is obtained by changing the signs.  Moreover

```text
s(e)-s(e-2)=-e,
t(e)-t(e-2)=e/5.                                      (12)
```

Thus (11) cancels the formal `eA_1` term against the two eigendirections in
(10).  This cancellation does **not** extend to the full rational block.
Exact substitution into

```text
S_(e-2)^(-1) Nhat_e S_e                              (13)
```

gives entry orders `-1,0,1,3`; the `e^3` coefficient is nonzero, rank one,
and square-zero.  It comes from coupling the quadratic shear with the
`e^(-1)` and lower Laurent layers.  Hence the most natural polynomial
unipotent normal form worsens the raw `O(e)` bound to `O(e^3)`.

This is a concrete resonance obstruction for the two-generator shear ansatz
(11).  It is not a proof that every rational moving frame fails: a successful
frame would have to solve the complete rational cohomological equation, not
only its first two Laurent layers, and would need polynomial bounds for both
the frame and its inverse.

## 6. Consequence for the full chain

The established local facts are:

1. the weighted block is an `O(e)` nilpotent shear;
2. its exterior two-area norm is genuinely `Theta(e^2)`;
3. adjacent steps cancel the quadratic vector term but retain `Theta(e)`;
4. the canonical quadratic shear normalization is resonant with lower
   Laurent layers and fails.

These statements do not imply factorial growth of the actual cap-to-bottom
chain, because endpoint planes may avoid the leading shear directions and
long products can have further cancellations.  Conversely, they do not give
the `O(log B)` Grassmann potential required by the assembly gate.  A valid
global argument must track the actual vertical two-plane and graph map, or
construct a full rational normal frame with proved polynomial condition.

## 7. Reproducer

`computations/t2_weighted_kernel_block.py` verifies exactly:

1. the fixed kernel basis and three raw-transfer calibrations;
2. common numerator/denominator degrees and all entry orders;
3. (4)--(8), including the exterior leading constant;
4. the surviving two-step coefficient in (9);
5. the rank-one splitting (6), the cohomological identities (10)--(12), and
   the rank-one `e^3` resonance in (13).

The optimized script computes the exterior leading term directly from
`wedge^2 A_1`; it does not enumerate 784 redundant rational minors.  Its
observed runtime under shared load is about 15--45 seconds with fixed-size
matrices.
