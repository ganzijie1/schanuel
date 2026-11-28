# Literal R-face to actual role-labelled chain comparison

Date: 2026-11-26

## 1. Verdict

There is an explicit typed rational chain comparison from the repaired literal
R-face complex to the `K0 tensor (A1 -> A0)` component of the actual
role-labelled endpoint.  It includes all 38 extra literal source labels and all
14 tail target rows at `q=2`; no tail equation is deleted and the coupling is
not set to zero.

The comparison is integral after multiplying its degree-one map by the optimal
controlled-isogeny factor `3`:

```text
d_actual J1 = J0 d_literal,
d_actual (3 J1) = 3 J0 d_literal.                    (1.1)
```

It is evaluation compatible.  Its local source formula is independent of `q`
and equivariant under multiplier-degree translation.  A stronger statement,
strict naturality under the naive inclusions of successive finite windows, is
false for the label-faithful target map.  The failure is a single moving top
boundary cell and is recorded explicitly below.

## 2. Typed objects

For every `q>=1`, let

```text
d_literal : L1(q) -> L0(q)
```

be the repaired R-face production matrix.  Let

```text
d_actual : A1(q) -> A0(q)
```

be the actual conormal-role differential for
`I=(V-U^2,W-UV)` at `(3,9,27)`.  Here every actual production label carries
the six roles

```text
(shifted_f,shifted_g,static_f,static_g,returned_f,returned_g),
```

and the evaluated role row is `(3,-9,0,0,-3,9)`.

At `q=2` the dimensions are

```text
d_literal : Q^56  -> Q^30,
d_actual  : Q^108 -> Q^16.                           (2.1)
```

The 56 literal sources consist of 18 actual production labels and 38 added
labels.  The 30 literal targets consist of 16 actual rows and 14 R-tail rows.
Embedding `A1 -> A0` in a fixed `K0` coordinate gives a typed map into the
actual `T1 -> T0`; no other totalization block is silently substituted.  The
checker constructs the complete `144 x 1164` differential at `q=2`, embeds
`J0 : Q^30 -> Q^144` and `J1 : Q^56 -> Q^1164`, and checks (1.1) there directly.

## 3. Target map and evaluation

Define `J0` to be the identity on the common 16 target labels.  It is zero on
13 of the 14 tail rows.  The remaining tail row is

```text
(q+2,0,0),
```

and is sent to `3^(q+2)` times the actual constant row `(0,0,0)`.  This is
forced by evaluation compatibility:

```text
epsilon_actual J0 = epsilon_literal.                 (3.1)
```

Crucially, the `(q+2,0,0)` row of `d_literal` is exactly zero.  Thus its
nonzero `J0` image repairs evaluation without changing `J0 d_literal`.  This
uses the tail row; it does not discard it.

## 4. The 38 added source labels

Production locality says that a source `(s,m,k)` meets only target degrees
`s` and `s+1` in the first ordinary-jet window.  Consequently its restriction
to the actual target depends on `(m,k)` but not on `s` or `q`.

The six actual local columns

```text
(m,k) in {0,1} x {0,1,2}
```

have rank six.  Every added pair used by the literal repair,

```text
m in {0,1,2,3,4},  k in {0,1,2,3,4,5},
```

where present in the fixed repair templates, has an integer coordinate vector
in those six columns.  The checker constructs and verifies all 15 required
vectors.  Translating the same local vector to degree `s` defines an integral,
block-diagonal interpolation map

```text
H_q : L1(q) -> Z^{6(q+1)}
```

with

```text
Phi_actual H_q = J0 d_literal.                       (4.1)
```

This is an all-window theorem from a finite local identity, not an inference
from the regression range.

## 5. Role lift and optimal denominator

Put the coordinates of `H_q/3` in the `shifted_f` role and put zero in the
other five roles.  Since that role has coefficient `3`, this gives `J1` and
proves (1.1).  The denominator `3` is minimal: every entry of `d_actual` is
divisible by `3`, whereas `J0 d_literal` contains a primitive common
production column with gcd one.  Therefore an integral `J1` preserving the
common target labels cannot exist.

The cleared map `3J1` is integer and its coefficient support is fixed per
source label.  At `q=2` its largest interpolation coefficient is bounded by
the fixed local table; it does not grow with the number of windows.

## 6. Window naturality boundary

Two different notions must not be conflated.

The source formula is shift-equivariant and window independent: the same local
interpolation is used at every multiplier degree, so it is compatible with
every interior window restriction.

Strict commutation with the naive full truncations `q+1 -> q` fails for `J0`.
The witness is `(q+2,0,0)`.  In window `q+1` it is a common actual row and `J0`
is the identity; after truncating the actual target to window `q`, that row is
deleted.  In window `q` it is the evaluation tail and `J0` sends it to
`3^(q+2)` times the constant.  The two composites differ by that nonzero
constant vector.

This is a rank-one boundary obstruction, not a bulk obstruction.  The minimal
label-faithful repair is one additional actual target boundary cell per window,
carrying `(q+2,0,0)` and its evaluation.  No added actual source is required
for the chain equation because the corresponding literal row is zero.  If
homology preservation is also demanded, that target cell must instead be
placed in an explicitly controlled contractible pair; this stronger
stabilization is not supplied here.

## 7. Consequence and boundary

Closed:

- a nonzero typed `J0/J1` comparison on the actual role-labelled component;
- all 38 added source labels and all 14 tail rows at `q=2`;
- exact chain and evaluation identities;
- fixed local integer interpolation for every `q`;
- the optimal denominator-three controlled isogeny;
- an exact obstruction certificate for strict naive-window naturality.

Still open:

- adding the single moving boundary cell to the actual finite-window system
  in a homology- and metric-controlled way;
- extending this component map to the full non-split four-face coupling with
  all owner assignments;
- the weighted T2 Gram pullback and terminal estimate.

## 8. Checker

Run

```text
python computations/t4_literal_r_actual_role_chain_comparison.py
```

It verifies exact rational identities for `q=1,...,6`, including the requested
`q=2` counts, and separately proves the finite local all-`q` formula.  It emits
`T4_LITERAL_R_ACTUAL_ROLE_CHAIN_COMPARISON=PASS`.
