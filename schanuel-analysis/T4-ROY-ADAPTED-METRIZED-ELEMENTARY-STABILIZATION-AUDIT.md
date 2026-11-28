# T4 Roy-adapted metrized elementary stabilization audit

Date: 2026-11-27

## 1. Verdict

The metric effect of the Roy-adapted ambient shear is exactly computable. Let

```text
P=I+e_0 v^T,              v_0=0,
```

so that the old lowest-jet row satisfies `lambda P=h` and `P E=E`. For every
positive definite Gram `G`, put

```text
G'=P^T G P.                                           (1.1)
```

The generalized spectrum of `(G',G)` has `n-2` unit eigenvalues and one
reciprocal pair

```text
lambda_+- =((sqrt(tau^2+4)+-tau)/2)^2,
tau^2=(e_0^T G e_0)(v^T G^(-1)v).                    (1.2)
```

Consequently the exact logarithmic two-sided distortion is

```text
log lambda_+=2 asinh(tau/2).                         (1.3)
```

If the metric is transported as in (1.1), the stabilized comparison is an
exact isometry by definition, the determinant is unchanged, the Roy
functional is literally the same transported functional, and the owner
`a=3` is not charged again.

If the consumer instead requires the old coordinate matrix `G` literally,
then invariance is false for every nontrivial shear. A nonidentity unipotent
matrix cannot be orthogonal for a positive definite form. Thus one needs an
explicit transported-metric contract or a quantitative comparison using
(1.2)--(1.3).

The current project has not emitted the global stabilized weighted T2 Gram
`G_T2,N,p`. Therefore this audit closes the rank-one spectral calculation and
gives a sufficient conditional bound, but cannot instantiate `tau_N` for the
actual asymptotic consumer.

```text
EXACT_RANK_ONE_PULLBACK_SPECTRUM                     PROVED
DETERMINANT_AND_OWNER_PRESERVATION                    PROVED
ROY_FUNCTIONAL_TRANSPORT                              PROVED
SUBCRITICAL_IF_LOG_TAU_IS_SUBCRITICAL                 PROVED
LITERAL_G_INVARIANCE                                  FALSE
GLOBAL_ACTUAL_T2_WEIGHTED_GRAM                        OPEN
SCHANUEL_PROVED                                       FALSE
```

## 2. Exact spectrum

Write

```text
a=G^(1/2)e_0,             b=G^(-1/2)v.
```

Since `v^T e_0=0`, one has `a^T b=0`. Relative to `G`, the shear is
unitarily equivalent to

```text
I+a b^T.
```

It is the identity on the orthogonal complement of `span(a,b)`. On that
two-plane its squared singular values have product one and sum `tau^2+2`,
where `tau=||a|| ||b||`. This gives (1.2), or equivalently

```text
det(G'-tG)/det(G)
 =(1-t)^(n-2)(t^2-(tau^2+2)t+1).                    (2.1)
```

The Loewner comparison is therefore exact:

```text
lambda_- G <= G' <= lambda_+ G.                     (2.2)
```

For the finite six-term row,

```text
v=(0,2,-3,0,-2,2),       ||v||_2^2=21.
```

With `G=I`,

```text
lambda_+=(23+5 sqrt(21))/2,
lambda_-=(23-5 sqrt(21))/2,
lambda_+ lambda_-=1.                                 (2.3)
```

This is a fixed finite distortion, not an asymptotic cost.

## 3. Subcritical bound

Without diagonalizing `G`,

```text
tau
 <=sqrt(kappa_2(G)) ||v||_2.                         (3.1)
```

Hence

```text
log lambda_+
 <=2 log(1+tau)
 <=log kappa_2(G)+2log(1+||v||_2)+O(1).              (3.2)
```

The non-split growth audit proves

```text
log(1+||v_N||)=o(N^u)
```

for one selected cocycle. Therefore the shear comparison is subcritical if

```text
log kappa_2(G_N)=o(N^u).                              (3.3)
```

Condition (3.3) is precisely the bidirectional weighted-Gram condition
already demanded by the endpoint identification audits. It is not currently
available because the global weighted source Gram and assembly map remain
open. A local rank-45 fibre Gram does not type-check as `G_N` on the actual
stabilized endpoint.

For a diagonal weight, (1.2) specializes to

```text
tau^2=G_00 sum_(i>0) v_i^2/G_ii,                     (3.4)
```

which may be much larger than the unweighted value if the constant coordinate
is heavily weighted relative to the Roy directions. Thus a coefficient-height
bound for `P` alone cannot replace (3.3).

## 4. Roy functional and owner

Let `lambda=e_0^T`. The finite shear satisfies

```text
lambda P=h,             P E=E.                       (4.1)
```

Thus `h(y)` on an old ambient value vector is exactly
`lambda(Py)`. The functional has not been approximated or rescaled; it is the
same covector under the based target transport. If the six ambient Roy values
are each small, their transported scalar remains the same six-term combination
with `l1` coefficient norm ten.

The primitive constant is fixed. Hence

```text
P(3E)=3E.                                             (4.2)
```

The rank-one stabilization has unit Smith factor and unimodular source and
target changes. It contributes no finite index. The separate actual-to-raw
evaluation comparison `Cone(3)->Cone(1)` remains the unique factor-three
controlled isogeny and must be charged once. Nothing in (1.1) introduces a
second factor three.

There is also an exact quotient observation. If `P` acts on a target endpoint
map `M` and fixes `E`, then

```text
PMx=3E iff Mx=3E.                                    (4.3)
```

Therefore a source-metric minimum-norm quotient consumer is unchanged by the
target shear itself. Only a simultaneous source basis change requires the
source Gram to be pulled back. This separates the target Roy transport from
the still-open T2 source-Gram assembly.

## 5. Literal-metric no-go

Suppose a contract requires both the nontrivial row transport and literal
metric equality

```text
P^T G P=G.                                           (5.1)
```

Then `P` is orthogonal for the positive form `G`. Positive-form orthogonal
operators are semisimple over `C`, while `P` is nontrivial unipotent. Hence
(5.1) forces `P=I`, contradicting `lambda P=h!=lambda`.

Accordingly the following three statements must not be conflated:

1. `det(P)=1`, which preserves total determinant volume;
2. transported equality `G'=P^TGP`, which is an exact change of coordinates;
3. literal equality `G'=G`, which is impossible here.

Even determinant equality `det G'=det G` does not control a selected quotient
or Gram minor. Those require the exact transport or the two-sided bound (2.2).

## 6. Interface with the current T2 consumer

The current T2 audits require a positive source Gram

```text
G_T2,N,p=A_N,p^T G_W,N,p A_N,p+K_N,p
```

on the actual stabilized coefficient source and maps `S_N,T_N` satisfying
the augmented endpoint square. This global `G_T2,N,p` and its assembly map
are still open. The existing local seven-layer Gram cannot be substituted.

Once that object exists, the Roy-adapted stabilization adds no new conceptual
metric gate. One either:

- transports it exactly through the elementary source/target operations; or
- verifies (3.3) and applies (2.2) with subcritical distortion.

If the final theorem is formulated with literal `G_T2,N,p` in fixed labels and
forbids pullback, the stabilization is incompatible by Section 5. The minimal
repair is to state the metric field functorially under based comparison, as
the existing pullback identity `G_actual=S^T G_T2 S` already anticipates.

## 7. Exact checker

Run

```powershell
python computations/check_t4_roy_adapted_metrized_stabilization.py
```

It verifies (2.1) for both the identity metric and a non-diagonal rational
positive metric, checks the exact finite eigenvalues, determinant preservation,
functional and owner transport, literal metric failure, and invariance of a
source-metric quotient under a target shear fixing `E`.
