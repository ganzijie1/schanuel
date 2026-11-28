# Resultant/exterior reduction after fixing the Roy-small vector

Date: 2026-11-26

## 1. Verdict

The coherent full-column frame is not the correct object after the
Waldschmidt--Roy step.  First fix one primitive Roy-small coefficient vector

```text
p_N in F_N(Z),
```

and only then form the actual relation-conditioned Macaulay endpoint

```text
M_N(p_N)=[B_N(p_N);c_N(p_N)].                         (1.1)
```

Here `c_N` is the primitive constant row and `B_N` contains the other rows in
the same saturated target lattice.  The endpoint required by the
contradiction is rank one even when the hypothetical relation variety has
positive dimension:

```text
Q_N=M_N(p_N)^(-1)(Z*1)/ker M_N(p_N).                  (1.2)
```

Thus neither a lower singular-value bound for every coefficient direction
nor a full-column inverse is needed.  What remains is an adjacent exterior
estimate on this one fixed object.

This change of target does **not** prove that the explicit confluent
divided-difference near-kernel is killed by the relation quotient.  The
near-kernel lives in the Roy coefficient space, whereas (1.2) is a quotient
of the multiplier/orbit-jet source after `p_N` has been fixed.  No current
map identifies these two source spaces in the direction needed for a
quotient.  The valid conclusion is only that the false full-frame lower
bound is no longer requested.

## 2. Exact pointwise exterior endpoint

The following construction is purely integral linear algebra and applies to
the actual matrix (1.1).  Put

```text
r=rank_Q B_N(p_N),
rank_Q M_N(p_N)=r+1.                                  (2.1)
```

Choose `r` independent rows `I` of `B_N(p_N)` and `r+1` source columns `J`
for which

```text
E_(I,J)=det([B_I;c]_J) != 0.                          (2.2)
```

Let `x_(I,J)` be the signed vector of `r`-minors of `B_(I,J)`, extended by
zero outside `J`.  Laplace expansion gives exactly

```text
B_N(p_N)x_(I,J)=0,
c_N(p_N)x_(I,J)=E_(I,J).                              (2.3)
```

If `a_N Z=im(M_N(p_N)) intersect Z*1`, then `a_N` divides every nonzero
`E_(I,J)`, and the rank-one quotient satisfies

```text
covol(Q_N)
 <= a_N ||x_(I,J)||_2/|E_(I,J)|.                     (2.4)
```

This is the smallest resultant/exterior endpoint: one adjacent maximal minor
and its boundary cofactor, not a determinant of the full coherent frame.
Taking all `(I,J)` is the pointwise resultant cover.  On a constant full-row
rank stratum, Cauchy--Binet gives

```text
sum_J |E_J|^2       =det(M_N M_N^T),
sum_J ||x_J||_2^2  =(n-r)det(B_N B_N^T).              (2.5)
```

Equations (2.3)--(2.5) show exactly where the primitive-Pluecker ratio enters.
They do not introduce a rank-times-height estimate.

## 3. The divided-difference direction: what is and is not removed

For the coherent matrix `G_N`, the explicit vector

```text
z_DD=(c_(h,A-a))_(a,h)
```

satisfies the proved factorially small bound for `G_N z_DD`.  Its type is

```text
z_DD in F_N(R),              G_N:F_N(R)->Y_N(R).       (3.1)
```

By contrast, the cofactor vector in (2.3) has type

```text
x_(I,J) in S_N(Z),          M_N(p_N):S_N(Z)->R_N^sat. (3.2)
```

Fixing `p_N` converts the first space from a variable domain into a parameter
of the second map.  Therefore `z_DD` is absent from the source of (1.2), but
it has not been algebraically quotiented out.  A claim that a restricted
domain removes it is valid only after emitting one labelled map

```text
i_N:F_N^restricted -> F_N
```

and proving simultaneously

```text
p_N in im(i_N),
z_DD notin im(i_N),
M_N(p_N) is the same endpoint consumed by the certificate.            (3.3)
```

No current all-window relation operator proves (3.3).  In particular, a map
from Roy coefficients to relation normal forms has the wrong variance to be
silently used as a quotient of the certificate source.

The near-kernel can still reappear after specialization as bad conditioning
of the adjacent exterior ratio.  The homogeneous family

```text
B(t,s)=[t,0],             c(t,s)=[s,t]                (3.4)
```

has `rank[B;c]=rank B+1` at every nonzero `(t,s)`.  For `t!=0`, every kernel
certificate is a multiple of `(0,1)` and its value is divisible by `t`, so

```text
||x||/|cx| >= 1/|t|.                                  (3.5)
```

At `t=0`, the short certificate `(1,0)` appears, but it does not lift to a
polynomial syzygy near that fibre.  Hence pointwise rank-one strictness alone
does not give a uniform endpoint estimate.  This is the exact residual form
of the conditioning problem.

## 4. Strict reduced theorem

For a fixed Roy-small vector `p_N`, define the **fixed-Roy exterior anomaly**

```text
REA_N=
 min_(I,J:E_(I,J)!=0)
 log(a_N ||x_(I,J)||_2/|E_(I,J)|).                   (4.1)
```

The minimal sufficient theorem for the certificate route is

```text
REA_N=o(N^u)                                          (FREA)
```

on the actual saturated relation endpoint, or the corresponding bound for
an integral linear combination of adjacent cofactor charts.  By (2.4),
`(FREA)` gives the required upper bound for the same rank-one quotient whose
evaluation at the Roy point gives the lower bound `N^(u+o(1))`.

This target is strictly weaker than all of the following:

```text
a lower frame bound for G_N on every Roy coefficient direction;
a short inverse for all columns of M_N(P);
a unit Bezout certificate;
a generic arithmetic resultant bound;
a globally basepoint-free polynomial syzygy family.
```

It is also stronger than pointwise rank strictness.  Across rank strata it
requires either a controlled kernel-sheaf saturation or, more economically,
a metrized finite-cutoff comparison of the adjacent determinantal ideals

```text
I_(r+1)(M_N)    and    m I_r(B_N),                    (4.2)
```

with all coefficient-dependent common divisors cancelled before estimating
height.  The direct-limit integral-closure identity is not yet an effective
finite-cutoff bound.

## 5. Relation to ordinary resultants and Khovanskii data

An individual curve resultant is a valid nonzero object, but every known
degree-times-height lower bound is supercritical throughout Roy's admissible
parameter region.  The exterior endpoint (2.3) instead retains all adjacent
chart cancellation.  A generic resultant may be used only to prove
nonvanishing or to organize the chart cover; estimating it before taking the
adjacent quotient loses the needed cancellation.

A fixed nonsingular Khovanskii certificate supplies local isolation of the
hypothetical low-transcendence point.  It does not itself bound `(4.1)`.
For a higher-dimensional relation variety the target constant is still one
primitive line, so the final quotient remains rank one.  Higher relation
dimension enlarges the Macaulay and syzygy modules but does not justify a
full-rank endpoint.

The next actual construction task is therefore narrowly typed:

1. bind the selected `p_N` to one labelled saturated map `M_N(p_N)`;
2. prove `rank M_N=rank B_N+1` on every actual degree/rank stratum;
3. compare the adjacent determinant lines at finite cutoff with structural
   cost `o(N^u)`;
4. use the cofactor/resultant charts only after their common base divisor is
   cancelled.

## 6. Status

```text
FIXED-ROY RANK-ONE ENDPOINT          EXACT REDUCTION
POINTWISE COFACTOR CERTIFICATE       PROVED
FULL-COLUMN FRAME REQUIREMENT        REMOVED FROM TARGET
DIVIDED-DIFFERENCE QUOTIENT CLAIM    NOT AVAILABLE
RANK-STRATUM CONDITIONING            OPEN
FINITE-CUTOFF FREA                   OPEN
SCHANUEL                             NOT CLAIMED
```

## 7. Checker

Run

```text
python computations/check_resultant_exterior_fixed_roy_endpoint.py
```

The checker uses only small integer matrices.  It verifies the cofactor
kernel/value identities, both Cauchy--Binet sums, the rank-stratum
conditioning example, the basic confluent divided-difference functional,
and the scope anchors above.

