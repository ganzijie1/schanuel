# RelativeDROCUnimodularExtension audit

Date: 2026-11-27

## 1. Verdict

There is an exact necessary and sufficient block criterion for extending the
relation-subblock DROC shear across the remaining production/SKI columns.
Write the actual SKI endpoint in its integral split form

```text
S=Z z direct-sum K,
M(tz+x)=a t E+B x,             a=3,                   (1.1)
```

and let the DROC reduction induce the owner-fixing target shear

```text
P=I+E q,                       q(E)=0.                 (1.2)
```

Then an integral source automorphism `S_rel`, preserving `z` and satisfying

```text
P M=M S_rel                                                   (1.3)
```

exists if and only if

```text
qM in a Hom(S,Z).                                      (1.4)
```

When (1.4) holds, put

```text
t=qM/a,
S_rel=I+z t.                                          (1.5)
```

Since `tz=qMz/a=q(aE)/a=0`, both (1.2) and (1.5) are
unimodular, fix `E` and `z`, and (1.3) follows exactly.  Conversely, in the
SKI block form any source automorphism preserving `z` and the bulk map has an
owner-row component `alpha` with `a alpha=qB`; hence (1.4) is necessary.

For the checked actual finite parabola/conormal endpoints `q=0,...,4`, the
natural literal six-row embedding

```text
h=(1,2,-3,0,-2,2) on the first six stable total-target labels,
lambda=e_0^T,
q=h-lambda                                             (1.6)
```

satisfies

```text
q M_q in 3 Z^(source rank)                             (1.7)
```

in every window.  The resulting `t_q=qM_q/3` has maximum coefficient `18`;
for every `q>=1` it has exactly forty nonzero labelled entries, `l1` norm
`232`, and identical semantic support and coefficients.  Thus the finite
owner-three absorption has a positive, prefix-compatible algebraic mode.

This does not yet close actual DROC.  The row in (1.6) is a literal finite
target-row embedding chosen to test the relative block condition.  The
current project has not identified those first six total-target rows with
the six Roy-polydisc halo rows used by the analytic DROC functional.  Nor has
it emitted the arbitrary-relation integral all-window endpoint.  Therefore
the relative **finite algebraic** Smith/owner gate closes for this candidate,
while the actual-labelled same-object and arbitrary-prime gates remain open.

```text
RELATIVE DROC BLOCK CRITERION                            qM IN aZ
CRITERION NECESSARY AND SUFFICIENT                      PROVED
OWNER AND CERTIFICATE FIXED                             PROVED
EXTRA SMITH FACTOR                                      UNIT
ACTUAL FINITE q=0..4 DIVISIBILITY BY 3                  PROVED
PREFIX-COMPATIBLE POSITIVE MODE q>=1                    PROVED
MINIMAL MOD-3 FAILURE MODEL                             PROVED
FIRST SIX TOTAL ROWS EQUAL ROY HALO ROWS                NOT TYPED
ARBITRARY-RELATION ALL-WINDOW RELATIVE EXTENSION        OPEN
ACTUAL SAME-OBJECT DROC                                 OPEN
SCHANUEL PROVED                                         FALSE
```

## 2. Necessary and sufficient block theorem

Choose the SKI source basis `(z,K)` and the target basis `(E,T_bulk)`.  Then

```text
M=[a  0]
  [0  B].                                              (2.1)
```

Because `qE=0`, write `q=(0,q_B)`.  Every source automorphism fixing `z` has
block form

```text
S_rel=[1  alpha]
      [0    V  ],                                      (2.2)
```

where `V` is unimodular.  Equation (1.3) is equivalent to

```text
B V=B,
a alpha=q_B B.                                        (2.3)
```

The first equation permits `V=I`.  The second has an integral solution if
and only if every entry of `q_BB=qM` is divisible by `a`.  This proves
(1.4).  With `V=I`, formula (1.5) is the unique rank-one certificate-adapted
solution.

The determinant lemma gives

```text
det P=1+qE=1,
det S_rel=1+tz=1.                                     (2.4)
```

Moreover

```text
P E=E,
S_rel z=z,
M S_rel=M+Mz t=M+aEt=M+EqM=P M.                      (2.5)
```

Thus the scalar owner `a`, its marked target line and its primitive source
certificate are all unchanged.  Composing (2.5) with the relation-subblock
DROC equivalence gives an overall unimodular extension with one unit
stabilizing pair.

For a general owner `a`, condition (1.4) is the exact local congruence
condition at every prime dividing `a`.  No condition is needed at other
primes.

## 3. Sharp minimal obstruction

The congruence cannot be omitted.  Let

```text
M=diag(3,1),       z=E=e_0,
q=(0,1),           P=I+Eq.                            (3.1)
```

Then `Mz=3E`, `qE=0`, but

```text
qM=(0,1) notin 3Z^2.                                 (3.2)
```

If an integral source automorphism fixing `z` satisfied `PM=MS`, comparison
of the owner coordinate on the second source basis vector would require
`3 alpha=1`, impossible.  Over `Q` the solution uses `alpha=1/3`, exactly
the forbidden owner denominator.  This is the smallest relative-DROC
modulo-three obstruction.

## 4. Actual finite-window calculation

For each `q=0,...,4`, let `M_q` be the literal signed
conormal/four-face endpoint and let `E_q` be its `(0,0,0)` constant target
coordinate.  The already proved source vector `z_q` has fixed coefficients

```text
(1,2,-3,0,-2,2)
```

on the first six production source labels and obeys `M_qz_q=3E_q`.

The total target is ordered by four-face `K_0` label and then by production
target label.  Put (1.6) on the first `K_0` block.  Direct exact multiplication
gives (1.7).  Therefore

```text
t_q=qM_q/3,
P_q=I+E_qq,
S_q=I+z_qt_q                                      (4.1)
```

are integral and satisfy all identities in (2.4)--(2.5).

The correction row has the following finite ledger:

```text
window q=0:  nnz(t_q)=24, max|t_q|=18, ||t_q||_1=168;
windows q>=1 checked through 4:
             nnz(t_q)=40, max|t_q|=18, ||t_q||_1=232. (4.2)
```

After decoding source coordinates as

```text
(relation block, K0 label, production source label, conormal role)
or
(four-face block, K1 label, production target label),
```

the semantic list for `q=1,2,3,4` is identical.  It is supported entirely
in the first relation block `K0=0`; no four-face correction occurs.  The
`q=0` row is its restriction to the labels present in that smaller window.
This proves literal prefix compatibility in the checked family, rather than
only equality of norms.

## 5. Exact remaining boundary

The positive calculation is algebraically stronger than a Smith-factor
comparison: it emits the actual target and source unimodular shears and fixes
both marked generators.  It closes the relative finite owner-three problem
for the row (1.6).

It does not prove that (1.6) is the analytic DROC row.  In existing documents
the six coefficients occur in three different typed locations:

```text
the first six production source labels carrying z_q;
the six formal r=2,H=3 ambient Roy jet values;
the first six literal total-target rows used in this finite test.          (5.1)
```

Equality of the coefficient lists does not identify these based objects.
The missing theorem must give the actual-labelled map from the formal Roy
jet packet to the total target and prove that its transported row is exactly
(1.6), or recompute (1.4) for the row it actually emits.

For an arbitrary relation prime it must additionally provide the integral
all-window endpoint, primitive relation-subblock split, the relative
congruence (1.4), prefix compatibility, and the same metric/Roy comparison.
The finite positive pattern is evidence and a precise acceptance test, not
that general theorem.

## 6. Exact checker

Run

```powershell
python computations/check_t4_relative_droc_unimodular_extension.py
```

The checker proves the abstract block identities and sharp negative model,
then scans the literal actual endpoints `q=0,...,4`, verifies divisibility,
owner/certificate preservation, exact intertwining, bounded correction
height and semantic prefix compatibility.

