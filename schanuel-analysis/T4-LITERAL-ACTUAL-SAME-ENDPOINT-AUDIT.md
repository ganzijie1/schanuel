# Literal reduced packet versus the actual 144x1164 endpoint

Date: 2026-11-26

## 1. Verdict

The emitted evaluation row is literally the same row on the shared production
target labels.  This closes the raw label-level evaluation comparison.

The literal reduced B/R packet is nevertheless not a based direct summand of the
actual `144x1164` endpoint.  There are three independent obstructions:

1. 38 repaired literal source labels are absent from the actual source;
2. even on the 18 common labels, the actual conormal roles contain the raw
   production column only with the finite factor `3`;
3. the reduced literal cokernel has too much free rank and 2-primary Smith torsion
   to be a direct summand of the actual cokernel.

Consequently the previous artificial `C_N=0` direct sum is a valid stabilization
prototype but cannot represent the actual endpoint.  Any same-endpoint theorem must
construct a nonzero coupling or controlled-isogeny cone that disposes of the extra
literal cokernel while preserving the actual `a=3` consumer.

## 2. Exact evaluation-label match

The actual raw production target at `q=2,A=B=1` is

```text
Y_raw={(t,j,r): 0<=t<=3, 0<=j<=1, 0<=r<=1},
card(Y_raw)=16.
```

The actual evaluation is

```text
epsilon[(t,j,r)] = 3^t if (j,r)=(0,0), else 0.       (2.1)
```

Both literal faces contain these 16 rows in exactly the same order, use the same
constant `E=e_(0,0,0)`, and the restriction of their evaluation row is exactly
(2.1), entry by entry.

The B face has eight additional colour-2 target rows; (2.1) vanishes on all of
them.  The R face has fourteen additional rows.  Its sole nonzero evaluation tail
is `(4,0,0)`, with value `3^4=81`, and that row is a structural zero row of the
literal production matrix.  Thus the evaluation identity is correct, but the R
target is not literally the actual `16+128` target with evaluation zero on the
last 128 rows; an evaluation-preserving target shear is required.

For every `q`, direct calculation from the production formula gives

```text
max |epsilon_q P'_f,q| = 3^q,
norm_1(epsilon_q P'_f,q) = (9*3^q-5)/2.              (2.2)
```

Hence the evaluation-compatible source split has logarithmic height `O(q)`, in
agreement with `T4-ACTUAL-EVALUATION-ROW-INTERTWINING.md`.  Its unweighted operator
norm is exponential in `q`, not `O(1)` or polynomial.  The earlier `O(1)` result
applies only to the constant-coordinate split.  A weighted metric may change this
conclusion, but the weighted T2 pullback is not currently available.

## 3. Source-label mismatch

The actual production block has 18 labels

```text
(s,m,k), 0<=s<=2, 0<=m<=1, 0<=k<=2,
```

and six conormal roles over every label, giving 108 columns.  The evaluated first
conormal differential has role coefficients

```text
(3,-9,0,0,-3,9),                                    (3.1)
```

whose gcd is `3`.  Thus a common raw production column is obtained from the actual
roles only after division by `3`; this is exactly the existing controlled-isogeny
factor, not an integral label inclusion.

At `q=2` each repaired literal face has 56 source labels.  Eighteen are the common
labels above, while 38 added labels use modes up to `4` and Euler orders up to `5`.
No source cell with those labels exists among the actual 108 raw columns.  The other
1056 actual columns are conormal/four-face totalization cells built over the same 18
base labels, not the missing raw high-mode/high-order production columns.

Therefore there is no label-preserving source embedding of the literal repair into
the displayed actual split decomposition.

## 4. Stable Smith obstruction to a direct summand

Splitting the literal `a=1` unit pair removes one unit Smith block and leaves its
cokernel unchanged.  At `q=2` the exact reduced cokernels have:

```text
B: free rank 3, nonunit Smith factors (2,8,8),
R: free rank 7, nonunit Smith factors (2,2,2,2,2,2,2,8).  (4.1)
```

The actual endpoint has

```text
coker(Phi_actual)=Z^2 direct-sum (Z/3)^13 direct-sum Z/6, (4.2)
```

so its free rank is two and its entire 2-primary part is one `Z/2`.

If either reduced literal map were a based direct summand of the actual endpoint,
its cokernel would be a direct summand of (4.2).  Formula (4.1) contradicts both the
free-rank and 2-primary requirements.  Adding contractible unit blocks changes
neither cokernel, so stabilization does not remove this obstruction.

This does not rule out a nontrivial chain comparison.  It proves that such a
comparison cannot have `C_N=0`: its coupling/cone must kill the extra free and
2-primary classes and must carry the factor-three controlled isogeny explicitly.

## 5. Actual split decomposition comparison

The existing actual decomposition is

```text
M_actual=[a1  0; 0  R_actual],
target dimensions 16+128,
source dimensions 108+1056.                         (5.1)
```

The actual evaluation is (2.1) on the first 16 rows and zero on the final 128.
The literal B/R target dimensions at `q=2` are respectively 24 and 30, and their
reduced source dimensions are both 55.  Dimension alone would allow maps into the
128-dimensional extension, but the label and Smith checks above show that no based
direct-summand map can do so.

The remaining admissible target is therefore an explicit non-split diagram

```text
D_N=[P_N C_N; 0 R_N]
```

with evaluation compatibility

```text
lambda_raw C_N + lambda_ext R_N=0,
```

and a controlled equation

```text
d_N C_N=P_N X'_N+Y'_N R_N,
d_N divides D_fin(N).                                (5.2)
```

The current literal repair supplies candidate local face data, but it does not emit
`C_N` in the actual 108+1056 bases.  That emitted coupling is now the minimal
same-endpoint task; another direct sum cannot solve it.

## 6. Status correction

Closed:

- evaluation labels and constant agree on the common 16-row production block;
- evaluation height on the literal packet is explicit with log height `O(q)`;
- label-preserving and based-direct-summand embeddings are ruled out exactly.

Open:

- emission of the actual coupling `C_N` connecting the literal face repair to
  (5.1);
- an evaluation-compatible controlled null-homotopy for that coupling;
- the weighted T2 Gram pullback and terminal estimate.

Thus `MetrizedAugmentedEndpointBridge` and Gate I remain open, now for a narrower
reason: a nontrivial same-endpoint coupling is mandatory.

## 7. Checker

`computations/t4_literal_actual_same_endpoint_audit.py` verifies the exact label
intersections, evaluation restrictions, source-height formula at `q=2`, conormal
factor three, literal Smith groups and the actual documented cokernel.  It reports
`literal_reduced_direct_summand_possible=False` and
`nontrivial_coupling_required_for_same_endpoint=True`.
