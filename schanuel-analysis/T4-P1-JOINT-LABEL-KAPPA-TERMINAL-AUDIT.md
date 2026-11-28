# T4 P1 joint label-kappa terminal audit

## 1. Scope and verdict

This audit does not contract the Heisenberg packet to central multiplication.
It retains the two lower-depth labels together with the primitive mixed class

```text
x = log(3),
y = log(6),
kappa = q XY + v XZ.
```

For the path from the tangential base point at zero to `z=1/3` on
`P1-{0,1,infinity}`, the resulting joint integral terminal has the following
exact properties.

```text
joint rank:                         3
Smith factors:                     (1,1,1)
singular values:                   (1,1,sqrt(2))
least singular value:              1
integral split retraction:         yes
```

Thus retaining `x,y` removes the label-loss obstruction of a central-only
terminal.  The joint lattice is saturated and kappa is not repaid by an
integral divisibility at the ordered level.

It still does not give a strict post-return gain.  The two unit label columns
force the least singular value to be exactly one.  Normalized `F/V` return is
also exactly one.  Therefore the best ordered rational bound is the critical
equality

```text
beta_post = 1,
log(beta_post) = 0,
```

not a strict inequality.  Passing to the complete BCH/antisymmetric lattice
costs index `2`, and any nontrivial inverse different gives a further strict
loss.  Near-tight Galois frames can reduce that loss but cannot change it into
a gain.

The actual integral crystalline Smith profile is now proved for every
`p>=5` by the integral Frobenius-invariant path theorem together with the
triangular-Frobenius Smith lemma.  This removes a supplier gap but does not
change the equality below or create a positive F/V reserve.  No Schanuel
proof is claimed.

## 2. The full lower-depth plus kappa matrix

Use the ambient integral basis

```text
x, y, qXY, uXZ, vXZ, uYZ, vYZ.
```

The inclusion of the retained terminal lattice is

```text
          x  y  kappa
x       [ 1  0   0 ]
y       [ 0  1   0 ]
qXY     [ 0  0   1 ]
uXZ     [ 0  0   0 ]
vXZ     [ 0  0   1 ]
uYZ     [ 0  0   0 ]
vYZ     [ 0  0   0 ]
```

Call this matrix `J`.  Exact Smith reduction gives

```text
SNF(J) = (1,1,1).
```

Consequently its image is a saturated rank-three direct summand.  An explicit
integral retraction reads the `x`, `y`, and `qXY` coordinates; it satisfies

```text
R J = I_3.
```

This is the precise improvement over the central multiplication audit.  The
terminal does not try to reconstruct `x` and `y` from kappa.  It carries them
as independent primitive channels.

The metric Gram matrix is

```text
J^t J = diag(1,1,2).
```

Therefore

```text
sigma(J) = (1,1,sqrt(2)),
sigma_min(J) = 1,
volume(J) = sqrt(2).
```

The central direction creates a volume increase, but not a uniform
least-singular-value increase.  A determinant-only argument would see
`sqrt(2)` and overstate the result.  The two lower-depth unit directions are
the exact worst directions.

## 3. Ordered and BCH lattices

At depth two use the ordered word packet

```text
(I36,I63).
```

The symmetric and antisymmetric coordinates are

```text
S = I36 + I63 = x y,
A = I36 - I63.
```

On the complete packet the coordinate change is

```text
(x,y,I36,I63) -> (x,y,S,A),

H = diag(I_2, [[1,1],[1,-1]]).
```

Its exact invariants are

```text
SNF(H) = (1,1,1,2),
|det(H)| = 2,
H^t H = diag(1,1,2,2).
```

The complete BCH packet is therefore an index-two sublattice of the ambient
integer `(S,A)` lattice.  Equivalently, `S` and `A` have the same parity.

Keeping only `(x,y,A)` removes the index: the corresponding rectangular map
has Smith factors `(1,1,1)`.  But that map kills the symmetric vector

```text
(I36,I63) = (1,1).
```

It is a lossy quotient of the depth-two packet, not a complete terminal
return.  The nonlinear numerical identity `S=xy` does not make this a linear
inverse on the period lattice.  Hence a label-complete linear audit must
either remain in ordered coordinates or pay the exact BCH index `2`.

## 4. Two different Frobenius ledgers

The path-coordinate central class and the CE class kappa have different
weights.  They must not be conflated.

### 4.1 Path-coordinate packet

For `(x,y,z)` on the associated graded,

```text
F_path = diag(p,p,p^2),
V_path = diag(p,p,1),
F_path V_path = p^2 I_3.
```

The determinant valuations are

```text
v_p det(F_path) = 4,
v_p det(V_path) = 2,
v_p det(p^2 I_3) = 6.
```

The normalized return is exactly one.

### 4.2 CE packet

The covector weights in the CE representative move kappa to Frobenius
eigenvalue `p^4`.  On `(x,y,kappa)` the formal ledger is

```text
F_CE = diag(p,p,p^4),
V_CE = diag(p,p,p^2),
F_CE V_CE = diag(p^2,p^2,p^6).
```

The determinant valuations are

```text
v_p det(F_CE) = 6,
v_p det(V_CE) = 4,
v_p det(F_CE V_CE) = 10.
```

Again the normalized return is exactly one.  Neither ledger supplies a
positive reserve for the BCH index, the different, or a comparison defect.

For the actual `z=1/3` torsor, only the graded slopes are presently verified.
Endpoint-dependent Coleman path terms may change the integral Smith matrix.
At `p=2,3`, separate log-semistable lattices are required.  Consequently the
formal exact cancellation cannot be promoted to an actual integral path
return without the missing crystalline computation.

The triangular-Frobenius Smith lemma sharpens this boundary.  If the two
endpoint correction paths are integral in the ordered word lattice, their
central mixing is automatically `p`-divisible and the Smith factors remain
`(1,p,p,p^2)`.  Thus explicit coefficient evaluation is unnecessary; the
remaining hypothesis is correction-path integrality.  This refinement does
not change the critical terminal equality proved here.

## 5. Galois frame and different costs

Let `K/Q` have degree `d`, integral trace Gram matrix `T`, and discriminant
`D_K=det(T)` up to sign.  Base change of `J` to `O_K` preserves its Smith
primitivity.  The problem arises on returning specified embedding
coordinates.

The trace-dual return has matrix `T^-1`.  For the three retained coefficient
channels it is

```text
diag(T^-1,T^-1,T^-1).
```

There are two related but distinct arithmetic costs.

```text
common denominator exponent:       exponent(O_K#/O_K),
three-channel covolume index:       |D_K|^3.
```

If the full BCH comparison is also made over `O_K`, its rational-prime index
is `2^d`.  The combined covolume index is therefore

```text
2^d |D_K|^3.
```

The exact examples are

```text
K                         different exponent   ordered index   BCH index
Q(sqrt(5))                5                    5^3             2^2 5^3
cyclic cubic, disc 49     7                    49^3            2^3 49^3
```

No factor `1/d` is being charged.  These are inverse-different and BCH
lattice costs.

## 6. Near-tight frame bound

For the full real embedding frame `B`, one has

```text
B^t B = T.
```

Using forward and backward least-singular-value bounds separately gives

```text
sigma_min(B) sigma_min(B^-1)
    = sqrt(lambda_min(T)/lambda_max(T))
    = 1/sqrt(cond(T))
    <= 1.
```

Equality is possible only for a tight scalar Gram matrix.  It gives exact
return, not gain.  For the two checked fields the factors are approximately

```text
Q(sqrt(5)):                0.6180339887
cyclic cubic, disc 49:     0.2210688645
```

The exact Gram characteristic polynomials are

```text
lambda^2 - 5 lambda + 5,
lambda^3 - 21 lambda^2 + 77 lambda - 49.
```

Thus a near-tight frame can move the analytic loss toward one.  It cannot
make the frame-return product exceed one.  Moreover, exact composition may
cancel the analytic condition number while the integral inverse-different
index remains.  Operator norm and lattice index must be kept as separate
ledgers.

## 7. Post-return inequalities

Use the multiplicative threshold `beta_post>1`, equivalently
`log(beta_post)>0`, for a strict terminal reserve.

For the rational ordered packet,

```text
beta_joint = sigma_min(J) = 1,
beta_FV = 1,
beta_post = 1.
```

This is a closed nonnegative equality but not a strict positive reserve.

For the complete BCH packet over `Q`, the exact lattice index gives

```text
beta_post <= 1/2 < 1.
```

For a nontrivial number field, even before BCH conversion, the return has a
nontrivial different exponent and three-channel covolume index.  Both the
operator-denominator ledger and the determinant ledger are therefore strict
losses.  Adding BCH only worsens them.

The outcome is

```text
ordered Q joint terminal:           SATURATED, CRITICAL EQUALITY
complete BCH Q terminal:            STRICT LOSS
ordered nontrivial Galois terminal: STRICT LOSS IN ARITHMETIC LEDGER
Galois plus BCH terminal:           STRICTER LOSS
strict post-return reserve:         NOT OBTAINED
```

This no-gain result is stronger than the previous central-only rank
obstruction: the labels are now fully retained and the integral joint matrix
is valid.  What fails is the strict quantitative inequality, not the rank or
saturation.

## 8. What would be needed to turn equality into gain

A positive continuation must add a mechanism that raises the least singular
value in the two lower-depth directions, rather than only lengthening the
central column.  It must also be compatible with the same integral packet.
Examples of the required form are:

1. additional independent rows coupling nontrivially to both `x` and `y`;
2. a proven weighted metric whose smallest eigenvalue exceeds one after its
   own normalization costs;
3. an exact integral crystalline path matrix at a good prime;
4. an integral Galois return avoiding a specified-embedding trace-dual split;
5. a proof that all new rows are genuine periods of the same object and not
   duplicated lower-depth products.

Central repetitions alone increase determinant volume but leave the unit
label directions unchanged.  They cannot provide the required strict bound.

## 9. Reproduction

Run

```text
python computations/check_t4_p1_joint_label_kappa_terminal.py
```

The checker verifies the joint Smith form, an explicit integral retraction,
the exact Gram spectrum, ordered/BCH Smith index, the lossy antisymmetric
quotient, both `F/V` ledgers, trace Gram and inverse-different data, the
three-channel discriminant index, and the post-return inequalities.

## 10. Machine-readable status

```text
P1_ENDPOINT: 1/3
JOINT_TERMINAL_CHANNELS: (x,y,kappa)
JOINT_TERMINAL_SMITH: (1,1,1)
JOINT_TERMINAL_SINGULAR_VALUES: (1,1,sqrt(2))
JOINT_TERMINAL_SATURATED: TRUE
ORDERED_Q_POST_RETURN_BOUND: 1
ORDERED_Q_STRICT_GAIN: FALSE
FULL_BCH_INDEX: 2
FULL_BCH_POST_RETURN_STRICT_LOSS: TRUE
THREE_GALOIS_CHANNEL_DIFFERENT_INDEX: |D_K|^3
NEAR_TIGHT_FRAME_CAN_EXCEED_ONE: FALSE
ACTUAL_Z_ONE_THIRD_INTEGRAL_CRYSTALLINE_MATRIX: PROVED_SNF_FOR_P_GE_5
STRICT_POST_RETURN_INEQUALITY: NOT_OBTAINED
SCHANUEL_PROVED: FALSE
```
