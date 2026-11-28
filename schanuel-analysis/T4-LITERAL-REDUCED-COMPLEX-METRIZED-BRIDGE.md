# All-q literal T4 reduced complex and metrized bridge boundary

Date: 2026-11-26

## 1. Result

For each repaired literal face `f in {B,R}` and every `q>=1`, the primitive
`a=1` constant pair can be split integrally with a source change whose forward
and inverse norms are independent of `q`.  The literal two-step attachment then
lies exactly in the reduced source, and the standard Euclidean quotient metric is
the Schur complement of the pulled-back Gram.

This gives an explicit split reduced-complex instance of the extension equation.
It does not identify the literal packet with the actual all-parameter weighted T2
endpoint.  For the coefficient-evaluation node `(u0,colour,jet)=(3,0,0)`, the
evaluation-compatible split is also explicit and has logarithmic height `O(q)`.

## 2. Explicit primitive split

Write

```text
A_f,q=P'_f,q : X_f,q -> Y_f,q,
E=e_(0,0,0),
A_f,q x_f=E.
```

The fixed preimages from the `q=1` window have

```text
norm_1(x_B)=171,       norm_1(x_R)=269.
```

Their coefficients at `(0,4,2)` for B and `(0,4,0)` for R are `-1`.
Consequently, putting `x_f` first and retaining all standard source vectors except
that pivot gives a unimodular matrix `V_f,q`.  Let `pi_E` be the standard constant
coordinate, and put

```text
c_f,q = pi_E A_f,q V_f,q restricted to columns 1,...,
Q_f,q  = [1  -c_f,q; 0  I],
U_f,q  = V_f,q Q_f,q.                                (2.1)
```

After moving the row `E` first,

```text
A_f,q U_f,q = [1  0; 0  R_f,q].                     (2.2)
```

This is an equality over `Z`, not a rational Smith splitting.  It is uniform in
`q`: `x_f` is supported in source degrees zero and one, while the target row `t=0`
can only see source degree `s=0` by `0<=t-s`.  Thus every nonidentity entry of
(2.1) already occurs in the fixed local window.

The exact norm ledger is

| face | `norm_1 U` | `norm_1 U^-1` | `norm_inf U` | `norm_inf U^-1` |
|---|---:|---:|---:|---:|
| B | 172 | 170 | 253 | 43 |
| R | 270 | 269 | 311 | 63 |

Hence

```text
cond_2(U_B,q)^2 <= 318101960,
cond_2(U_R,q)^2 <= 1423039590,                       (2.3)
```

for every `q`.  The constant-coordinate split therefore has an `O(1)`, not merely
polynomial, metric distortion.

## 3. Reduced two-step complex

Let `S_f,q` be the repaired all-q literal attachment.  Since

```text
A_f,q S_f,q=0
```

and the first row in (2.2) is `[1,0,...,0]`, necessarily

```text
U_f,q^(-1) S_f,q = [0; S_f,q^red],
R_f,q S_f,q^red=0.                                  (3.1)
```

Thus the reduced complex is explicit:

```text
Z^(2q) --S_f,q^red--> X_f,q^red --R_f,q--> Y_f,q^red.
```

No constant-image Smith factor remains in it.  The old `a=1` consumer was removed
as a contractible primitive unit pair, exactly once.

## 4. Gram Schur pullback

Give the original source its standard based Euclidean metric and put

```text
G_f,q=U_f,q^T U_f,q
     =[g00 g0r; gr0 Grr].                            (4.1)
```

The metric on the quotient by the split unit direction is not `Grr`.  It is

```text
G_f,q^red=Grr-gr0*g00^(-1)*g0r.                     (4.2)
```

The checker verifies (4.2) is positive definite and uses it on the exact reduced
source in (3.1).  Bounds (2.3) control this standard-Euclidean pullback uniformly.
They say nothing about the weighted falling/Birkhoff Gram required by T2.

## 5. Evaluation-compatible split

Use the coefficient-evaluation row already employed by the finite actual endpoint,

```text
epsilon_q(t,j,r)=3^t if (j,r)=(0,0), and 0 otherwise,
```

and set

```text
lambda_q=epsilon_q A_f,q.
```

Replacing `c_f,q` in (2.1) by `lambda_q V_f,q` on the remaining columns gives an
integral source basis whose reduced vectors lie in `ker(lambda_q)`.  Dually, the
target basis `E, y_j-epsilon_q(y_j)E` puts the reduced target in
`ker(epsilon_q)`.  In those bases the evaluation augmentation is exactly

```text
epsilon_q=[1,0],       lambda_q=[1,0].               (5.1)
```

The checker constructs both unimodular changes on the original labelled matrices
and verifies (5.1), the block split, and descent of the attachment.  Production
support gives the exact size bounds

```text
max |epsilon_B,q|=3^(q+1),    max |epsilon_R,q|=3^(q+2),
max |lambda_f,q|=3^q.                              (5.2)
```

All remaining entries are finite sums of these powers with a fixed number of local
roles, so the forward and inverse logarithmic heights are `O(q)`.  Under the Roy
scaling `q<=N^(6/5)`, this is `o(N^(27/20))`.  Thus evaluation compatibility and
its quantitative height are closed for this literal all-q packet.  This does not
prove descent through an arbitrary relation quotient or identify the packet with
the actual forward-closed endpoint.

The distinction between height and condition number is essential here.  In the
standard unweighted norm, `norm_1(lambda_q)=(9*3^q-5)/2`; hence the evaluation-
compatible coordinate change is exponential in `q`, not `O(1)` or polynomial.
Only its logarithmic height is subcritical.

## 6. Combination with the nontrivial consumer

Keep the actual nontrivial consumer as an independent block

```text
P_N=D_T2,N,       im(P_N) intersect Z E_T2=3 Z E_T2.
```

After deleting the literal unit pair, the split stabilized endpoint is

```text
D_N^split = [P_N  0; 0  R_f,q].                     (6.1)
```

In the extension notation this is the explicit instance

```text
C_N=0,       X_N=0,       Y_N=0,
C_N=P_N X_N+Y_N R_f,q.                              (6.2)
```

This is an artificial stabilization, not a decomposition of the actual
`144x1164` endpoint.  `T4-LITERAL-ACTUAL-SAME-ENDPOINT-AUDIT.md` proves that the
literal reduced cokernel cannot be a based direct summand of the actual cokernel.
Thus (6.1)--(6.2) show only that the two consumers can coexist abstractly; they do
not supply the required same-endpoint map.

If the reduced literal target is placed in the evaluation kernel as in Section 5,
then `lambda_ext R_f,q=0`; the distinguished constant and evaluation consumer stay
entirely in `P_N`.  Hence the positive generator remains `3`, rather than being
incorrectly replaced by the split literal generator `1`.

For an orthogonal stabilized metric

```text
G_N^split=diag(G_T2,N,G_f,q^red),                    (6.3)
```

the minimum norm of the `3E_T2` equation is exactly the minimum norm in `P_N`.
The extension block cannot lower it because its distinguished target coordinate is
zero.  Formula (6.3) is valid for any supplied positive `G_T2,N`; this note does not
supply or identify that weighted metric.

## 7. What this does and does not close

Closed for the all-q literal packet:

- explicit integral removal of the `a=1` unit pair;
- an `O(1)` source condition number in the standard Euclidean metric;
- exact descent of the attachment to a reduced two-step complex;
- the quotient Gram as a Schur complement;
- an exact evaluation-compatible integral split of logarithmic height `O(q)`;
- a split extension equation with `C_N=X_N=Y_N=0` for an artificial stabilization;
- preservation of an independently supplied `a=3` consumer.

Still open for `MetrizedAugmentedEndpointBridge`:

1. descent of the evaluation-compatible split through an arbitrary relation
   quotient and the actual returned faces;
2. a non-split based chain map identifying `R_f,q` inside the actual T4/T2
   endpoint; a direct-summand map is ruled out by free-rank and 2-primary Smith
   obstructions;
3. the all-parameter weighted T2 Gram and terminal estimate;
4. the mandatory nonzero coupling `C_N` after the real forward-closed core
   transport, and its controlled null-homotopy.

Therefore the literal reduced block has a uniform `O(1)` Euclidean split and can
coexist with the `a=3` consumer without changing it, but it cannot yet be claimed as
the actual weighted T2 bridge.

## 8. Checker

`computations/t4_literal_reduced_complex_bridge.py` constructs (2.1)--(5.2) exactly
for regression values `q=1,...,4`.  The all-q conclusion uses the proved fixed-support
and production-support argument, while the samples guard the labelled implementation.
It explicitly reports both `weighted_t2_gram_identified=False` and
`same_actual_endpoint_identified=False`.
