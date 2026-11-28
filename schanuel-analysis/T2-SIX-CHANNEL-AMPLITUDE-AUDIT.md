# T2 six-channel amplitude audit

Date: 2026-11-25

## 1. A necessary correction to the proposed exponential scale

In the constant `2+2+2+2` flag, the first diagonal block `C_4(e)` has
pointwise characteristic roots tending to `-2+-sqrt(3)`.  Those roots are
not invariants of the nonautonomous difference equation because a moving
basis is transformed by

```text
H_e -> S_(e-2)^(-1) H_e S_e,
```

not by pointwise similarity.  The exact rational gauge

```text
S_e=[1 0; e 1]
```

gives a bounded block with expansion

```text
S_(e-2)^(-1) C_4(e) S_e
 =[-5 -3; -8 -5] + e^(-1)[-4 -3; -8 -6] + O(e^-2).       (1)
```

Its two exponential roots are therefore

```text
rho=-5-2sqrt(6),       sigma=-5+2sqrt(6),                 (2)
```

with `rho sigma=1`.  A further formal gauge, written explicitly in the
checker, diagonalizes (1) through order `e^-1`:

```text
diag(rho,sigma) (1+e^-1) + e^-2 offdiag(-sqrt(6)/4,sqrt(6)/4)
 + O(e^-3).                                                (3)
```

Consequently the earlier candidate `(-2-sqrt(3))^n` is not established as a
BT exponential scale.  It was obtained from pointwise characteristic roots
before regularizing the moving basis.  The corrected colour-frozen candidate
is `rho^n`.

## 2. The exact colour-frozen 12-dimensional quotient

Let `W` be the fixed hyperbolic two-plane and let `V=ker(Q)/W`, split into
the three rational two-blocks.  In exterior degree two,

```text
(W wedge V) / (wedge^2 W)                                  (4)
```

is an exact 12-dimensional quotient for the colour-frozen kernel transfer.
The checker constructs the full `28 x 28` compound matrix and verifies that
the induced matrix on (4) is exactly

```text
H_e tensor diag(C_1(e),C_2(e),C_3(e)).                     (5)
```

After (3), (5) has six expanding and six contracting formal channels.  The
three near blocks have limits

```text
J_1=[1 0;  1 1],   J_2=[1 0; -1 1],   J_3=[1 0; 1 1].     (6)
```

Their `e^-1` coefficients are also computed exactly.  Thus the expanding
six-vector satisfies, for the colour-frozen quotient,

```text
z_(e-2)^+ = rho(1+e^-1)
             diag(C_1(e),C_2(e),C_3(e)) z_e^+
             + O(e^-2) z_e^-.                              (7)
```

On a segment `B <= e <= 2B`, the off-diagonal local remainder in (7) has
sum `O(B^-1)`.  Together with `|sigma/rho|<1`, this is the correct starting
point for an effective dichotomy estimate.  The constant Jordan terms in
(6) allow one power of the number of steps.  Hence a **colour-frozen**
endpoint pairing can have power `B^1` or `B^0`; the `B^1` coefficient is the
pairing of the endpoint data with the three nilpotent directions.  Its
nonvanishing has not been proved.

## 3. Why this is not yet the actual six-channel system

The actual Q-initial chain advances the colour at every regular step.  In
normalised coordinates this inserts

```text
D_((j+1)/j)=I+j^-1 J+O(j^-2).                              (8)
```

Use the exact invariant quotient section, the fixed kernel flag, and the
moving gauge `S_e` above to express `J`.  The resulting connection has

```text
rank(J_(quotient -> kernel))=2,
rank(J_(kernel -> quotient))=2.                            (9)
```

These are exact symbolic ranks.  Moreover, in this gauge the nonzero
quotient-to-kernel entries have polynomial orders

```text
-1, 0, 2, 3,                                               (10)
```

while the kernel-to-quotient entries have order zero.  Thus (8) is not an
`O(e^-1)` perturbation of (7); along `e asymp B` it can contain terms as large
as `e^3/j`.  In particular, summing the `O(e^-2)` remainder of the
colour-frozen system does **not** provide an error bound for the actual
orbit.  The colour connection also changes quotient degree in exterior
power, so it can couple (4) to exterior channels outside the proposed six.

There is a stronger exact Newton obstruction to repairing this by a diagonal
power gauge.  In the displayed ten-dimensional frame, the colour generator
contains the two-edge cycle

```text
quotient coordinate 0 -> kernel coordinate 4 -> quotient coordinate 0
```

with entry orders `2` and `0`.  Under a gauge `diag(e^d_i)`, the two orders
become

```text
2+d_0-d_4,       d_4-d_0,
```

whose sum is always `2`.  They therefore cannot both be nonpositive.  No
diagonal pure-power rescaling of this exact quotient/kernel frame makes the
colour generator bounded.  A successful joint frame must use a genuinely
non-diagonal shear, a ramified/exponential scale, or a larger coupled Newton
block.

This is the precise obstruction to assigning a proved `B` power or a scalar
`c_parity` at present.  It is structural, not a failure of numerical fitting.

## 4. Evans/Wronskian check

The simplest alternative would be an exact adjoint transport of the two
defect kernel covectors.  If it existed, adjacent values of one parity would
satisfy a row-space identity involving `N_(B+2)` or its inverse.  Exact checks
for `5<=B<=12` give combined row rank four in all four natural orientations;
closure would require rank two.  This rules out those specific identities on
the checked cases, but it is deliberately not stated as an all-`B`
nonexistence theorem.  A larger Evans system remains possible.

## 5. Precise remaining lemma

There are now two valid routes:

1. construct a joint mode-colour moving frame in which the exterior
   connection has a closed six-dimensional leading quotient and a summable
   complement, then evaluate its two parity endpoint amplitudes; or
2. retain the larger quotient/kernel exterior system, prove an exponential
   dichotomy for it, and show that the actual cap and defect covectors have a
   nonzero pairing on its leading bundle.

Only after one of these steps may one assert

```text
D_B=c_parity rho^n B^p (1+O(B^-1)),   c_parity != 0.       (11)
```

At present neither `p`, `c_parity`, nor the effective error in (11) is proved
for the actual colour-varying chain.

## 6. Checker

`computations/t2_six_channel_amplitude_audit.py` verifies exactly:

1. the moving-gauge correction (1)--(3);
2. the exact 12-dimensional quotient (4)--(5);
3. the six-plus-six formal split and the Jordan limits (6)--(7);
4. the bidirectional colour leakage ranks and orders (9)--(10);
5. the positive two-edge Newton cycle excluding bounded diagonal power
   gauges;
6. the bounded Evans row-space checks.

It reports `actual_six_channel_closure=False` and
`evans_all_B_claim=False` explicitly.
