# Low-contact scalar layers do not beat capacity under additive accounting

Date: 2026-11-28

## 0. Verdict

For the scalar rectangular capacity rate

\[
 G(c)=c\operatorname{arctanh}(c)+\frac12\log(1-c^2),
\]

one has the global elementary inequality

\[
 G(c)\ge \frac12c^2,\qquad 0\le c<1.                \tag{0.1}
\]

Consider layers with dimensions `D_l`, contact orders `N_l`, and contact
fractions `c_l=N_l/D_l`. If a proposed multilevel construction adds contact,
dimension, and scalar capacity costs, then

\[
 \sum_l D_lG(c_l)
 \ge \frac12\sum_l\frac{N_l^2}{D_l}
 \ge \frac{(\sum_lN_l)^2}{2\sum_lD_l}.               \tag{0.2}
\]

Thus decomposing a fixed positive terminal contact density into arbitrarily
many low-density scalar layers does not make an additive capacity ledger
subextensive. The companion scalar-composition audit strengthens this: if
the final output is flattened to one scalar rectangle, its cost is
`G(sum c_l)`, independently of cancellations between intermediate layers.

```text
ADDITIVE_LOW_CONTACT_LAYER_SPLITTING:                NO_CAPACITY_GAIN
TERMINAL_FIXED_DENSITY_WITH_ADDITIVE_COST:           EXTENSIVE
MAXIMUM_INSTEAD_OF_SUM_LAYER_COST:                   REQUIRED_NEW_INPUT
FROBENIUS_LIKE_MULTIPLICITY_COMPRESSION:             OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Proof

Differentiate the gap:

\[
 G'(c)=\operatorname{arctanh}(c)\ge c,
 \qquad G(0)=0.
\]

Integration proves (0.1). Applying it to every layer gives the first
inequality in (0.2). The second is weighted Cauchy--Schwarz:

\[
 (\sum_lN_l)^2
 =\left(\sum_l\frac{N_l}{\sqrt{D_l}}\sqrt{D_l}\right)^2
 \le \left(\sum_l\frac{N_l^2}{D_l}\right)\left(\sum_lD_l\right).
\]

Equality in the quadratic relaxation occurs when every layer has the same
contact fraction. Uneven splitting is worse at this level.

## 2. Consequence for multilevel theta

Ordinary multiplication adds vanishing orders, bidegrees, and logarithmic
height ledgers. It is therefore inside the additive regime of (0.2), in
agreement with the exact no-window result in
`T4-THETA-PREFIX-COMPOSITION-SAME-MAP-AUDIT.md`.

A useful multilevel theta operation must violate at least one additive
premise in a mathematically controlled way. The desired contract is:

```text
terminal contact       comparable to sum_l N_l,
ambient dimension      substantially below sum_l D_l, or reused once,
adelic height charge   substantially below sum_l D_l G(c_l),
same marked object     preserved through the return.
```

This is the exact sense in which RH-style multilevel theta must simulate
multiplicity here. Merely producing many independent short low-order
relations does not satisfy the contract.

## 3. Reproduction

Run

```powershell
python computations/check_t4_h3_low_contact_multilevel_capacity_ledger.py
```

The checker verifies (0.1) numerically on a dense grid and (0.2) on exact
rational layer families. The proof above is analytic.

The stronger final-object dichotomy is in
`T4-H3-LOW-CONTACT-MULTILEVEL-SCALAR-NOGO.md`.
