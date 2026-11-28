# T2 final Plucker pairing: cancellation and asymptotic frontier

Date: 2026-11-26

## 1. Exact object and theorem boundary

Let `p_B` be the primitive 45-coordinate Plucker vector of the transported
two-plane at mode 4, and let `q_B` be the primitive Plucker vector of the
explicit two-dimensional bottom annihilator.  The final closure is nonzero
if and only if

```text
a_B = <q_B,p_B> != 0.
```

The exact transfer proves this for the bounded range already recorded in
`T2-CLOSURE-RECURRENCE-AUDIT.md`; it does not prove it for every `B`.
All statements below about dominance or asymptotic scaling are therefore
diagnostics for the missing all-`B` theorem, not substitutes for it.

## 2. A fixed-coordinate dominance proof fails

Write the pairing as 45 signed terms and put

```text
N_B = sum(-q_B[I]p_B[I] : q_B[I]p_B[I] < 0),
P_B = sum( q_B[I]p_B[I] : q_B[I]p_B[I] > 0).
```

Exact arithmetic for `8 <= B <= 16` gives `N_B>P_B`, hence the observed
negative sign.  The largest term is always the coordinate `(5,7)` and is
negative, but it contributes only about 16--20 percent of the total absolute
mass and never exceeds the whole positive mass.  Thus the implication

```text
one fixed negative Plucker coordinate dominates all positive coordinates
```

is false on the tested range.  A proof based on that inequality cannot be
repaired merely by sharpening constants.

The five largest coordinates stabilize substantially around

```text
(5,7), (6,7), (6,9), (6,8), (7,9),
```

with mixed signs.  This supports using them as a graph-chart or asymptotic
packet, but not as a one-term cone.

## 3. The pairing is a high-cancellation observable

The ratio `P_B/N_B` is already above `0.9994` at `B=8` and reaches
`0.999869...` at `B=16`.  The scaled relative deficit

```text
B^2 (N_B-P_B)/N_B
```

lies between approximately `0.033` and `0.0382` for `8 <= B <= 16`.
This is evidence that the leading normalized positive and negative masses
cancel and that the sign first appears at a lower asymptotic order.

The scaled deficit is not constant: it changes near the moving central
defect and differs across parity branches.  Consequently a valid asymptotic
proof must retain the odd/even defect and recovery maps.  Fitting one scalar
constant to the bounded data would discard a load-bearing transition.

## 4. Correct reduced target

### 4.1 Exact fixed bottom form in graph coordinates

There is a stronger exact reduction than the 45-coordinate diagnostic above.
Let `t=B-1`, let `K` be the fixed eight-column basis of `ker Q`, and let
`G_t` be the colour gauge.  For the explicit raw bottom covectors `C(t)`,
direct symbolic multiplication gives

```text
C(t) G_t^(-1) K = diag(t^(-2),t) F,                    (1)

F = [0 -61/27 0 -1/9 -2/9 1/9 0 -4/9
     0    0   14/9 1/6  1/3 1/2 -14/9 0].             (2)
```

This is an identity in `Q(t)`, not an interpolation from integer samples.
The determinant of the row scale is `1/t`, so it is positive and nonzero
for every relevant `t`.  If `Z_B` is the final `8 x 2` graph matrix from the
invariant-quotient splitting, bottom transversality is therefore exactly

```text
det(F Z_B) != 0.                                      (3)
```

Equivalently, the actual vertical two-plane must avoid the fixed six-plane
`ker F` in `ker Q`.  Thus the moving bottom kernel in ambient coordinates
is a gauge artefact: in the graph chart the forbidden Schubert divisor is
fixed.  This reduces the final observable from a 45-term pairing to one
fixed `2 x 8` projection followed by one `2 x 2` determinant.

The reduction does not by itself prove (3).  The graph chart requires the
quotient projection to stay invertible, and avoidance of `ker F` is still
the desired terminal transversality.  It does, however, identify the
smallest natural interval-cone target: a component of

```text
{Z : all entries of FZ have prescribed signs, det(FZ)>0}.                (4)
```

On exact samples `6<=B<=10`, all four entries of `FZ_B` are negative and
`det(FZ_B)>0`; `B=5` has a different entry-sign cell but the same positive
determinant.  These are diagnostics only.  No invariance of (4) under the
16-coordinate Riccati map has yet been proved.

There is an additional exact compatibility with the constant kernel flag.
For the hyperbolic invariant plane `W` from
`T2-KERNEL-INVARIANT-FLAG.md`, direct multiplication gives

```text
F W=0.                                                   (4a)
```

Thus `F` descends to the six-dimensional quotient `ker Q/W`.  In exterior
degree two the terminal observable factors through
`wedge^2(ker Q/W)`, of dimension 15, and annihilates both `wedge^2 W` and
`W wedge (ker Q/W)`.  This is stronger than merely fixing the bottom
Schubert divisor.

The quotient endpoint can be normalized completely.  Starting from a fixed
complement to `W`, choose two rational right-inverse columns for the induced
rank-two map and append a basis of its four-dimensional kernel.  The resulting
eight-dimensional adapted basis has determinant `-243/854` and gives

```text
F_adapted=[0_(2x2) | I_2 | 0_(2x4)].                 (4b)
```

Therefore the terminal functional on `wedge^2(ker Q/W)` is exactly the
single quotient Plucker coordinate `(0,1)`.  This does not make the transport
one-dimensional: the joint mode-colour evolution can still feed that output
from all 15 quotient exterior coordinates.  It does make the endpoint
consumer canonical and removes any ambiguity about which linear combination
must be shown nonzero.

### 4.2 Why the 45-term `B^-2` deficit is not the asymptotic target

The split into positive and negative absolute masses depends on the ambient
Plucker coordinates.  It is not preserved by the exact passage to (1)--(3).
In the fixed form, write

```text
FZ_B=[a b; c d],       det(FZ_B)=ad-bc.              (5)
```

For `B>=6` in the checked window, `ad` and `bc` are both positive and the
sign is the strict slope ordering `ad>bc`.  But the exact values of

```text
B^2 |ad-bc|/(|ad|+|bc|)
```

for `B=7,8,9,10` are approximately

```text
0.9100, 0.6747, 0.4640, 0.3231,
```

and continue to decrease over this window.  Hence the nearly constant
`B^2(N_B-P_B)/N_B` of the 45-term absolute-mass partition cannot be promoted
to the first intrinsic coefficient of the closure determinant.

The reduced behavior is consistent with the two columns of `FZ_B` aligning
along a dominant projective direction, with (5) measuring a subleading
Wronskian.  However, (4a) proves that this is **not** directly the six-channel
`W wedge (ker Q/W)` amplitude from
`T2-SIX-CHANNEL-AMPLITUDE-AUDIT.md`: the endpoint observable kills that
entire sector.  The correct joint mode-colour asymptotic must track the
15-dimensional `wedge^2(ker Q/W)` sector and the colour-connection leakage
into it.  A scalar asymptotic for the 45-term mass deficit, or control of the
old six-channel quotient alone, is not enough.

The next proof target is therefore a two-branch, defect-aware
fixed-Schubert/Wronskian theorem for the actual graph orbit:

1. prove the quotient projection used by the 16-coordinate graph chart stays
   invertible through the defect, recovery, and remaining regular steps;
2. express the joint mode-colour exterior transport in the flag induced by
   `W`, retaining the coupling into the 15-dimensional
   `wedge^2(ker Q/W)` sector rather than discarding it;
3. propagate a rigorous odd/even asymptotic enclosure for the surviving
   scalar `wedge^2 F(wedge^2 Z_B)`;
4. prove its first nonzero parity-specific amplitude has the orientation
   corresponding to `det(FZ_B)>0`, or prove directly that the orbit remains
   in the fixed Schubert component (4);
5. convert the same enclosure into a rational reciprocal-height bound.

The old six-channel `W wedge (ker Q/W)` control may enter the coupled source
analysis, but (4a) shows that its endpoint amplitude alone can never certify
the closure: one must prove the nonzero signed amplitude after leakage into
`wedge^2(ker Q/W)`.

The existing coarse local-height estimate already gives `O(B log B)` after
nonvanishing.  Hence the missing task is the signed transversality statement,
not a polynomially conditioned Birkhoff frame for every local step.

## 5. Reproducer

`computations/t2_plucker_dominance_scan.py` computes all comparisons above
with exact integers.  Decimal values are presentation-only; sign, mass
dominance, term ordering and the scaled rational deficit are formed before
conversion to floating point.  The script also maps the 45 array positions
back to their two-index Plucker coordinates.

`computations/t2_fixed_bottom_graph_form.py` proves (1)--(2) symbolically.
Its optional exact scan forms `FZ_B` directly from the actual graph orbit and
reports only sign and scale diagnostics; it makes no all-`B` claim.
