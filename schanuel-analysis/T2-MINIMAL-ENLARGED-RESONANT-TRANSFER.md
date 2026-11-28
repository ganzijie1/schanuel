# T2 minimal enlarged resonant transfer

Date: 2026-11-26

## 1. Outcome

Adjoining coordinate `2` to the square-zero chain `1 -> 3` gives the minimal
three-dimensional resonant state

```text
E={2,1,3}.                                           (1)
```

Its exact `e^1+e^0` dynamics, extracted from the actual ten-dimensional
operator after the verified slope Schur step, is

```text
M(e,z) = [ C       0 ]
         [ d(e,z) -10],                              (2)

C = [  1/5  -3/20]
    [-32/5   -1/5],       C^2=I.                    (3)
```

The forcing row is

```text
d(e,z)=(a(z),e+b(z)),                                (4)

a(z)=8(2z^2+1)^2/(15z^2),
b(z)=(56z^4+15z^3+166z^2-6)/(15z^2).                (5)
```

For fixed `z>0`, a linear polynomial shear transforms (2) exactly to

```text
diag(C,-10).                                         (6)
```

Consequently the enlarged resonant extension contributes a polynomial factor
of degree at most one.  It produces neither logarithmic nor factorial growth.
The constant normal form still has exponential modes `1,-1,-10`; the
polynomial statement concerns the additional factor caused by the resonant
extension.

The separately isolated scalar block `-12z^2 e+O(1)` remains factorial-type.
The conclusion above applies only to the enlarged state (1), not to the full
ten-dimensional operator.

## 2. Why three dimensions are minimal

Before enlargement, the leading square-zero block on `{1,3}` is

```text
e E_(3,1).
```

The first order-zero homological obstruction is

```text
-32/5 E_(1,2).                                      (7)
```

Therefore coordinate `2` must be included to close the shortest resonant
path

```text
2 --(-32/5)--> 1 --e--> 3.                          (8)
```

In the ordered basis `(2,1,3)`, the actual leading and order-zero matrices
are

```text
B_1^E = [0 0 0]
        [0 0 0]
        [0 1 0],

B_0^E = [ 1/5  -3/20   0]
        [-32/5  -1/5   0]
        [ a(z)   b(z) -10].                         (9)
```

Equations (2)--(5) are exactly `eB_1^E+B_0^E`, not a fitted model.

## 3. Exact polynomial normalizing shear

Let

```text
Q(e,z) = [I_2 0]
         [q   1],       q(e,z)=e q_1+q_0(z).         (10)
```

The shifted difference-gauge equation is

```text
Q(e-2,z)^(-1) M(e,z) Q(e,z)=diag(C,-10),            (11)
```

equivalently

```text
d(e,z)-10q(e,z)-q(e-2,z)C=0.                        (12)
```

Since the spectral gap matrix has

```text
det(10I+C)=99,                                       (13)
```

the solution is unique in the affine-linear class:

```text
q_1=(32/495,17/165),                                 (14)

q_0,1=8(2772z^4+396z^3+4868z^2+165)/(49005z^2),
q_0,2=(6336z^4+1683z^3+18544z^2-660)/(16335z^2).    (15)
```

All denominators in (15) are nonzero for `z>0`.  On each compact interval
`[z_0,z_1]` inside the positive ray, `q_0`, `Q`, and their inverses are
uniformly bounded after the explicit linear factor `e q_1` is separated.

Equation (11) gives the growth classification without a Levinson theorem.
There is no `1/e` Jordan accumulation that could generate a logarithm and no
diagonal positive power of `e` that could generate a factorial.  The only
extra coordinate cost is the degree-one polynomial shear (10).

## 4. Four-step transfer with actual dynamics

Allow four independent positive parameters `z_0,z_1,z_2,z_3`, and put

```text
d_r=d(e-2r,z_r),       r=0,1,2,3.                   (16)
```

The four-step transfer of the actual two-layer resonant dynamics is

```text
F_4=M(e-6,z_3)M(e-4,z_2)M(e-2,z_1)M(e,z_0)

   = [I_2   0   ]
     [L_4  10000],                                   (17)

L_4=d_3 C-10d_2+100d_1 C-1000d_0.                  (18)
```

This is a product of the dynamical matrices (2), not a product of frame
connections.  Its upper block is `C^4=I`, and its lower scalar is
`(-10)^4=10000`.

The coefficient of `e` in (18) is independent of all four `z_r`:

```text
[e]L_4=(-3232/5,-5151/5).                           (19)
```

Thus varying `z` on a compact positive interval changes only the bounded
constant part of `L_4`; it cannot change the degree-one classification.

For an explicit uniform bound, define

```text
A_K=sup_K |a(z)|,     B_K=sup_K |b(z)|,
D_K(e)=|e|+6+max(A_K,B_K).                           (20)
```

Since the infinity row norm of `C` is `33/5`, equations (18)--(20) give

```text
||L_4||_infinity
 <= [(33/5)(1+100)+10+1000] D_K(e).                 (21)
```

This bound is crude but explicit and uniform in `z_0,...,z_3 in K`.

## 5. Fixed-parameter closed form

For `z_0=...=z_3=z`, equation (17) becomes

```text
F_4 = [1 0 0]
      [0 1 0]
      [L_0 L_1 10000],                              (22)

L_0=-8(1212ez^2+8484z^4+1212z^3+14900z^2+505)/(15z^2),

L_1=-(5151ez^2+19392z^4+5151z^3+56760z^2-2020)/(5z^2).
                                                               (23)
```

The polynomial gauge gives the independent endpoint identity

```text
F_4=Q(e-8,z) diag(I_2,10000) Q(e,z)^(-1),            (24)
```

which the checker verifies against the direct four-matrix product.

## 6. Exterior-power impact

Use the ordered exterior basis

```text
(2 wedge 1, 2 wedge 3, 1 wedge 3).
```

From (22), the second exterior transfer is exactly

```text
Lambda^2 F_4 = [ 1    0     0]
               [L_1 10000   0]
               [-L_0  0   10000].                  (25)
```

The top exterior transfer is

```text
Lambda^3 F_4=det F_4=10000.                          (26)
```

Therefore the exact polynomial degrees in `e` are

```text
Lambda^1: degree 1,
Lambda^2: degree 1,
Lambda^3: degree 0.                                  (27)
```

The order-one exterior coefficients are

```text
Lambda^1: (2,0)=-3232/5,  (2,1)=-5151/5,
Lambda^2: (1,0)=-5151/5,  (2,0)= 3232/5.            (28)
```

There is no quadratic exterior penalty: because `Q-I` has only one modified
row, every exterior minor contains at most one factor from `q(e,z)`.  The top
exterior power loses the polynomial factor entirely since `det Q=1`.

For varying `z_r`, equations (17)--(18) give the same exterior structure as
(25)--(26), with `L_0,L_1` replaced by the two entries of `L_4`.  Hence the
degree statement (27) is uniform on compact positive intervals.

## 7. Evidence boundary

The four-step transfer above is exact for the canonical `e^1+e^0` resonant
state extracted from the actual ten-dimensional dynamics.  It is materially
different from the pure connection cocycle studied previously.

However, the full ten-dimensional transformed step also contains
`O(e^-1)` terms and couplings to the other seven complement coordinates.
The three-dimensional state has not been proved invariant under those lower
layers.  Because large off-diagonal factors can amplify lower terms, this
report does not silently identify (17) with the exact projected four-step
transfer of the untruncated ten-dimensional rational matrix.

Closing that remainder requires either an exact invariant graph or a
four-step accumulated-remainder estimate.  Neither is supplied by Levinson
here, and Levinson is not invoked.

Not proved:

```text
exact invariance of E under all negative Laurent layers;
summability of the discarded ten-dimensional remainder;
the full endpoint exterior transfer;
any all-B or Schanuel conclusion.
```

## 8. Reproduction

Run

```text
python computations/check_t2_minimal_enlarged_resonant_transfer.py
```

The checker reconstructs the actual ten-dimensional operator, re-extracts
the two resonant Laurent layers, verifies (9)--(15), multiplies the four
dynamical matrices with independent `z_r`, and checks the first three
exterior powers.  No 45-dimensional symbolic exterior matrix is formed.
