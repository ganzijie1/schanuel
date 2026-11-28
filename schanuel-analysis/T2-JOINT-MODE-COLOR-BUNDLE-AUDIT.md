# T2 joint mode-colour bundle audit

Date: 2026-11-25

## 1. Correction to the colour-frozen reduction

Let the fixed quotient/kernel splitting have dimensions `2+8`.  The actual
post-defect state is a two-plane, so its unconditional regular-step state is
in

```text
Lambda^2(Q+K)=Lambda^2 Q + (Q wedge K) + Lambda^2 K,
dimensions          1          16             28.                 (1)
```

The old 12-dimensional object `W wedge (K/W)` is an exact quotient only for
the colour-frozen kernel transfer.  It is not an actual-chain quotient.

In the exact moving quotient/kernel flag frame, the colour generator has
both off-diagonal ranks equal to two:

```text
rank(Q -> K)=2,       rank(K -> Q)=2.                              (2)
```

The induced derivation on (1) has exact nonzero representatives in every
adjacent direction

```text
0 <-> 1 <-> 2                                                     (3)
```

of quotient degree.  The checker prints the four rational functions and
proves that they are nonzero for every integer `e>=6`; the only nontrivial
numerator and the common section denominator have strictly positive
coefficients after `e=x+6`.

Consequently the smallest closed **union of whole quotient-degree layers**
is the complete 45-dimensional exterior square.  This is a precise closure
statement, not a proof that the 45-dimensional rational difference module
is irreducible.  A smaller parameter-dependent subbundle could still exist.

## 2. Joint Newton correction

The earlier colour-generator audit found the two-edge cycle

```text
quotient 0 -> kernel 4 -> quotient 0
```

with polynomial orders `2,0`.  From this it correctly followed that the
bare generator cannot be made bounded by a diagonal power gauge.

The actual colour step is not the bare generator.  It is

```text
D_((j+1)/j)=I+J/j+O(j^-2).                                         (4)
```

On a joint bulk ray with `z=e/j` bounded and nonzero, every nonidentity
generator edge loses one `e`-order.  Thus the cycle orders become

```text
(1,-1),                                                            (5)
```

whose sum is zero.  A shear with `d_4-d_0=1` changes both orders to zero.
Therefore the positive-cycle obstruction in the colour-frozen audit does
**not** survive joint mode-colour scaling.  At this stage that reopened a
diagonal Newton shear as a candidate pending the complete edge graph; the
regional follow-up below subsequently excludes it by a different self-loop.

## 3. What is and is not proved

Proved exactly:

1. the decomposition and dimensions `1+16+28=45`;
2. bidirectional vector leakage (2);
3. all four adjacent exterior couplings (3), uniformly nonzero for `e>=6`;
4. failure of the old two-cycle no-go after the `1/j` factor is included;
5. 45 is the minimal closure among unions of the three whole degree layers.

Not proved:

1. the complete `45 x 45` joint Laurent-order table;
2. a bounded joint shear for every edge, including the top region `j=O(1)`;
3. irreducibility or true minimality among arbitrary moving rational
   subbundles;
4. an exponential dichotomy for the complete actual chain;
5. nonzero endpoint pairing for all `B`.

In particular finite `B` computations are not used as an all-parameter
argument.  The next valid step is a regional Newton analysis (top cap,
joint bulk, defect/recovery, bottom cap), followed by matching of the
leading bundles and an endpoint transversality proof.

### Regional follow-up

`T2-JOINT-REGIONAL-NEWTON-AUDIT.md` now completes the diagonal-power
feasibility test in the joint bulk.  Although the old two-edge cycle is
balanced, the complete regular-step graph has an exact vector self-loop of
order `+1`, and `Lambda^2` has an exact `(3,9)` self-loop of order `+1`; both
have leading coefficient `12 z^2` on `e/j=z!=0`.  Hence diagonal power
shears are excluded in this frame.  General non-diagonal frames and all
three boundary regions remain open.

## 4. Reproducer

`computations/t2_joint_mode_color_bundle.py` is a light exact checker.  It
constructs only the ten-dimensional colour generator and four exterior
representatives; it deliberately does not allocate all 2025 compound
entries.  It reports

```text
full_45_by_45_order_table_proved=False,
all_B_endpoint_pairing_nonzero_proved=False.
```
