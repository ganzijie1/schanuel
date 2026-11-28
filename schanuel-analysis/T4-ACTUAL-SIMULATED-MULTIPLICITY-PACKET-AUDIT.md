# T4 actual simulated-multiplicity packet audit

Date: 2026-11-27

## 1. Verdict

The all-window actual T4 endpoint contains an exact growing filtered packet.
For window `q`, its associated-graded matrix is

```text
3 I_(q+1).
```

Consequently its first `r` blocks have nonzero determinant `3^r` and
three-adic determinant valuation `r`.  The blocks are literal distinct
production-degree blocks, not repeated estimates of one scalar.  The
distinguished constant certificate remains `a_q=3`, not `3^(q+1)`.

However, the fixed actual evaluation at the node `3` contracts this packet
to the one-row matrix

```text
[3, 3^2, ..., 3^(q+1)].
```

Its only nonzero Smith factor is `3`.  For every prefix of rank at least two,
the top exterior power of the evaluated map is zero.  Thus the same actual
evaluation cannot return the cumulative determinant valuation to the common
integer certificate.  This is a strict rank obstruction, invariant under
all source preprocessing and target shears that retain that evaluation.

```text
ACTUAL_GROWING_GRADED_PACKET: PROVED
PREFIX_NONVANISHING_BEFORE_EVALUATION: PROVED
CUMULATIVE_V3_BEFORE_EVALUATION: r ON PREFIX r
DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3
SAME_ACTUAL_EVALUATION_SMITH_CONTENT: 3
CUMULATIVE_RETURN_TO_COMMON_INTEGER: IMPOSSIBLE_FOR_THIS_PACKET
SIMULATED_MULTIPLICITY_PROVIDER_FOR_GATE_I: NOT_OBTAINED
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The actual packet

Use the production coefficient vector

```text
x=(1,2,-3,0,-2,2)
```

on the six labels `(s,m,k)` with fixed production degree `s`,
`m=0,1`, and `k=0,1,2`; put it in conormal role zero.  Denote the resulting
actual source vector by `z_s`.  Its supports are disjoint as `s` varies, and
the coefficient of its first label is one, so the family is primitive and
linearly independent over `Z`.

Let `E_s` be the actual target coordinate in the constant four-face
component at production row `(s,0,0)`.  The cutoff-independent production
identity at `s=0`, together with simultaneous translation of source and
target degrees, gives for every `0<=s<=q`

```text
M_q z_s = 3 E_s.                                      (2.1)
```

This is an identity in the literal labelled total endpoint, not in a model
or an abstract copy.  Put

```text
Z_r = span_Z(z_0,...,z_(r-1)),
Y_r = span_Z(E_0,...,E_(r-1)).
```

In the displayed primitive bases, the restriction `Z_r -> Y_r` is exactly
`3I_r`.  The filtration by prefixes has distinct rank-one associated-graded
quotients and

```text
det(M_q|Z_r)=3^r,
v_3(det(M_q|Z_r))=r,                                  (2.2)
```

for every `1<=r<=q+1`.  Hence every prefix is nonzero.  Its Smith list is
`(3,...,3)` of length `r`.

## 3. Why the constant certificate is still three

The distinguished constant line is `Z E_0`.  Equation (2.1) shows that an
image of `Z_(q+1)` lies in `Q E_0` only when all coefficients of
`E_s`, `s>0`, vanish.  Therefore

```text
M_q(Z_(q+1)) intersect Q E_0 = 3 Z E_0.               (3.1)
```

The original all-window SKI vector is precisely `z_0`; its primitive
functional still satisfies `u_q(z_0)=1`.  Thus adjoining the remaining
graded directions neither changes nor powers the oriented certificate:

```text
a_q=3.
```

This is the correct determinant-line interpretation of simulated
multiplicity: determinant valuation can grow on independent nonconstant
graded directions while the rank-one endpoint certificate is retained once.

## 4. Same-evaluation obstruction

Let `lambda_q` be the declared actual evaluation at the node `3`.  On the
selected target directions it is

```text
lambda_q(E_s)=3^s.
```

Combining this with (2.1) gives

```text
lambda_q M_q [z_0 ... z_q]
  = [3,3^2,...,3^(q+1)].                              (4.1)
```

The entries in (4.1) have gcd three.  Thus the one-row Smith normal form is
`[3,0,...,0]`, independently of `q`.  Separate divisibilities supplied by
the different `z_s` imply only their minimum/common content after this
contraction; they do not imply the sum of the determinant valuations.

More intrinsically, for `r>=2`,

```text
wedge^r(lambda_q|Y_r)=0                               (4.2)
```

because its target has rank one.  For any integral or rational source map
`A` and any return that is required to retain the same scalar evaluation,

```text
rank(lambda_q M_q A) <= 1.
```

Hence no preprocessing, random linear combination, filtration-preserving
shear, or Smith basis change can make its `r`-th determinant nonzero.  A
random method can select a generic new family of functionals, but that
changes the declared evaluation and is outside the same-object contract.

This proves a no-go only for transporting this packet's cumulative
determinant through the present scalar evaluation.  It does not rule out a
future same-object higher-rank alternating consumer already present in the
Common--Roy product formula.  Such a consumer would need an independently
proved comparison to the current evaluation, endpoint, Smith cost and
weighted metric; none is supplied here.

## 5. Exact finite experiments and all-window proof

`computations/check_t4_actual_simulated_multiplicity_packet.py` rebuilds the
literal total endpoint for `q=0,...,6`.  For every prefix it checks (2.1),
the extracted matrix `3I_r`, its Smith list and determinant valuation, the
unchanged constant-line intersection, and the evaluated Smith factor `3`.

The finite scans are regression evidence.  The all-window theorem follows
from two formulas already proved for the actual endpoint: the six-term
production identity is cutoff independent, and the production entry depends
on target/source degrees only through their difference.  Simultaneous
translation therefore proves (2.1) for every `q` and `s<=q`; all remaining
claims are the displayed diagonal and one-row calculations.

## Reproduction

```powershell
python computations/check_t4_actual_simulated_multiplicity_packet.py
```

