# T2 all-parity local WeightedTerminalEstimate

Date: 2026-11-26

## 1. Local theorem

For every central interface `B>=5`, choose the fixed odd/even charts proved
in the bordered-minor theorems.  Write `B=2j-1` or `B=2j`, with `j>=3`.
Then all three stack minors are nonzero and satisfy the uniform lower bound

```text
min(|m_A|,|m_C|,|m_AC|) >= 75/(29j^3).               (1.1)
```

Thus every odd defect and every even defect-plus-recovery activates the
terminal four-bundle with polynomial reciprocal coordinate height.  There is
one fixed chart per parity; no parameter-dependent chart switching remains.

This is a local central-interface theorem.  It does not identify the actual
global stabilized-source Gram or control the complete cap-to-bottom energy.

## 2. Even quantitative bounds

For `B=2j`, the exact even formulas have numerator/denominator degrees

```text
(18,21),       (17,20),       (28,31),               (2.1)
```

so each has order `j^-3`.  Let

```text
P=1728j^6+4968j^5+5616j^4+2880j^3+504j^2-72j-25,
Q=18j^4+36j^3+18j^2-1.                               (2.2)
```

On `j>=3`, one may use

```text
P >= 1000j^6,                  Q <= 32j^4,
j+1 >= j,                      2j+1 >= 2j,
8j^2-1 >= 7j^2,                8j^2-4j+1 >= 6j^2,
4j-1 >= 3j,                    6j^2-3j+1 >= 5j^2,
24j^2+30j+7 >= 24j^2,          8j^2+12j+5 >= 8j^2,   (2.3)
```

together with the elementary upper bounds for denominator factors.  Direct
substitution into the three proved formulas gives

```text
|m_A_even|  >= 175/(29j^3),
|m_C_even|  >= 125/(29j^3),
|m_AC_even| >=  75/(29j^3).                          (2.4)
```

The odd bounds are stronger, of order `j^-1`, so (1.1) follows for both
parities.

## 3. Entry and right-inverse growth

The odd branch retains the sharp local ledger

```text
stack entries O(j^17),          Cramer inverse O(j^86).              (3.1)
```

For even recovery there are two completed `20 x 20` solves.  A selected
block entry is bounded by `2^18 j^9`; both local determinants have degree 52
and explicit positive `c j^52` lower bounds.  Hence each solve entry is
polynomially bounded by `O(j^128)`.  Their recovered composition is
`O(j^256)`.  Adding the source frame and the two diagonal gauges gives

```text
even recovered stack entries = O(j^263).             (3.2)
```

Leibniz cofactors and (2.4) then give

```text
even 4-row supported inverses = O(j^792),
even 6-row supported inverse  = O(j^1318).            (3.3)
```

These exponents are deliberately coarse but completely polynomial; no
asymptotic cancellation is assumed.  The all-parity local Cramer bound is
therefore `O(j^1318)`, while (3.1) should be retained for odd inputs.

## 4. Weighted/falling coordinate condition

The common based factors remain:

```text
A=3 falling condition:       32,
constant kernel-flag condition: 78.                  (4.1)
```

For odd inputs, the mode weight and colour gauge give the previously proved

```text
kappa_odd <= 19968j^7.                                (4.2)
```

For even recovery, all relevant modes are at most `2j+2 <= (8/3)j` and the
second colour is `j+1 <= (4/3)j`.  Since the weight spread is three and the
colour-gauge spread is four,

```text
kappa_even
 <= 32*78*19j^3*4j^4
 = 189696j^7.                                         (4.3)
```

Thus a single all-parity local coordinate comparison is

```text
kappa_local <= 189696j^7.                             (4.4)
```

Charging its sixth exterior power and (1.1) gives

```text
all-parity local weighted reciprocal Pluecker height = O(j^45).       (4.5)
```

Combining one based transition with (3.3) gives the coarse even weighted
supported right inverse `O(j^1325)`.  Odd inputs retain `O(j^93)`.

## 5. Metric status

Closed locally for both parities:

```text
terminal rank four for every B>=5;
fixed parity charts and signs;
explicit reciprocal minor bound (1.1);
polynomial stack entries and supported right inverses;
falling/flag/weight/gauge condition ledger;
local weighted reciprocal Pluecker height O(j^45).     (5.1)
```

Still open globally:

```text
the actual positive Gram G_T2,N on the stabilized source;
an exact based pullback from this local frame to G_T2,N;
cap-to-bottom energy and accumulation across the regular bulk;
full 28-dimensional defect-image/seven-layer matching;
primitive integral normalization, minimum lattice denominator and BIR index;
the MetrizedAugmentedEndpointBridge/CommonRoy identification.          (5.2)
```

`T2-LOCAL-PRIMITIVE-LATTICE-NORMALIZATION.md` subsequently closes the
existence-and-height part of the first item locally.  Fixed dimensions,
fixed rational-function degrees and the nonzero minors in (1.1) imply that
clearing denominators, saturating the terminal image and choosing a primitive
integral basis cost only `O(log(j+1))`.  The exact minimum denominator and
exact BIR index, one integral lattice through all seven layers, and its map to
the actual T4 quotient remain open.

Accordingly the central local obstruction is closed in both parities, but
the determinant-tower `WeightedTerminalEstimate(N)` remains open because it
is a global same-object Gram/energy statement.

## 6. Methodological anatomy

### 6.1 Discovery path

The successful route had five distinct reductions.

1. The original `45 x 210` exterior maps at `B=5,6` showed rank four on the
   terminal sector, but did not suggest an all-parameter determinant.
2. Exterior linear algebra replaced that large map by the three row-space
   tests `rank[K;A]=4`, `rank[K;C]=4`, `rank[K;A;C]=6`.  This isolated exactly
   three Pluecker coordinates that a local inverse needs.
3. Finite samples discovered parity-stable charts, but were retained only as
   conjectural chart selection.  They were not used as the proof.
4. The moving frame was then inspected before expanding the transfer.  Its
   determinant is `4`, and the four inverse rows seen by the terminal bundle
   are constant.  This made each selected minor a Schur complement of one
   sparse bordered polynomial matrix.  Fraction-free elimination proved the
   odd and even factor formulas in characteristic zero.
5. Shifting `j=t+3` converted nonvanishing into coefficient positivity.  The
   same factor formulas then supplied quantitative lower bounds, while a
   separate degree/condition ledger converted them into right-inverse and
   weighted-coordinate bounds.

Keeping discovery, symbolic certification and metric conversion separate was
essential.  Interpolation found the right charts; it did not prove them.

### 6.2 Why fixed charts work

The terminal map is dual to

```text
(Abar tensor Cbar) -> wedge^2(V^*/K),   a tensor c |-> a wedge c.       (6.1)
```

Therefore full terminal rank depends only on the dimensions of `Abar`,
`Cbar` and their intersection.  The three fixed minors certify exactly those
three dimensions.  Once their factorizations have no roots on `j>=3`, a
chart atlas is unnecessary inside either parity: the same coordinate packet
supports a Cramer inverse at every parameter.

This use of a fixed Pluecker coordinate is legitimate because its reciprocal
is charged together with the based transition condition.  A nonzero minor
alone would not control metric height under an arbitrary rational change of
basis.

### 6.3 Why the weight normalization works locally

The local weighted metric is assembled from four named changes:

```text
falling jets, constant kernel flag, mode weights, colour gauge.         (6.2)
```

The first two have constant conditions `32` and `78`.  The latter two are
diagonal with fixed exponent spreads three and four.  Since every relevant
mode and colour is affine in `j`, their conditions are polynomial of total
degree seven.  The transition is paid once at the local interface; it is not
multiplied over the regular bulk.  This is why an `O(j^-3)` even minor still
gives polynomial weighted reciprocal height.

### 6.4 Reusable criterion

The method generalizes to another finite-width defect family if all of the
following hold:

1. compatibility and terminal rows have fixed dimensions;
2. local solve determinants have explicit nonzero polynomial lower bounds;
3. the terminal inverse-frame rows are constant or polynomially bounded;
4. one fixed chart, or a finite chart cover, has bordered determinants whose
   common zero set is absent on the admissible ray;
5. coordinate weights have bounded exponent spread and parameter dependence
   is affine or polynomial;
6. the target metric is connected to the local frame by an explicit based
   transition whose condition is charged exactly once.

Under these hypotheses, fraction-free bordered determinants give rank,
factor positivity gives reciprocal Pluecker height, and Cramer cofactors give
a polynomial local right inverse without expanding the full transfer.

### 6.5 Failure boundary

The argument does not survive unchanged if:

```text
every fixed chart crosses zero and no finite cover has a proved no-common-zero law;
the inverse terminal frame has uncontrolled poles or exponential height;
the weight spread grows with the global parameter;
the falling order grows without a separate condition estimate;
local inverse norms are multiplied step by step instead of controlled by one energy;
the coordinate Pluecker line is not identified with the primitive integral consumer;
or the stated local metric is not the pullback of the actual global Gram.          (6.3)
```

The present T2 proof hits the last three boundaries.  It controls the central
interface, but not accumulation through the bulk, primitive lattice/BIR
normalization, or the same-object `G_T2,N` pullback.  Those are genuine new
theorems, not missing constants in (1.1).

## 7. Checker

Run

```text
python computations/t2_all_parity_local_weighted_terminal.py
```

It verifies the even factor inequalities, combines them with the proved odd
bounds, and checks the condition/exponent ledger.  It does not rerun any
bordered determinant.
