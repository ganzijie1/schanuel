# Actual Hermite relations have a single frequency-grid carrier

Status: this note constructs the previously missing **quotient-data** map
from the displayed lower/upper Hermite relations to the two generators of
the frequency-grid Koszul complex.  It also corrects an important confusion:
the power of the one-chart Weyl operator is not the grid-intersection order.
The remaining task is to prove that this quotient-data complex is a filtered
quasi-isomorphic presentation of the whole truncated Hermite relation space.

## 1. The spectral transform is injective before evaluation on the grid

For a finite row functional `lambda=(lambda_(q,n))`, put

```text
S(lambda)_(e,d)(u,v)
 =sum_(ell,p,r>=0)
  binom(d,ell) lambda_(ell+p+r,e+p-r)
  u^p v^r/(p!r!).                                  (1.1)
```

Here `(e,d)=(i-j,i+j)` ranges over the rectangle `0<=i,j<=L`.  This is the
polynomial of Note 86 with `a=1`; a nonzero `a` only rescales `v`.

### Proposition 1.1 -- polynomial spectral injectivity

If all polynomials (1.1) vanish identically, then `lambda=0`.

### Proof

Descend in the radial index `q`.  In the coefficient of `u^p v^r` with
`p+r=q`, the term `ell=0` is

```text
lambda_(q,e+p-r)/(p!r!),                           (1.2)
```

while every `ell>0` has larger radial index and has already vanished.
The rectangle differences `e=i-j` fill every integer in `[-L,L]`; as
`p-r` fills `{-q,-q+2,...,q}`, these translates cover the entire allowed
row interval `[-L-q,L+q]` (adjacent translates overlap for `L>=1`).  Hence
every row coefficient at order `q` vanishes.  This proves injectivity.

This statement concerns the polynomial family before substituting the
finite grid nodes.  Grid evaluation itself is deliberately not injective
after the first block.

## 2. Why only one grid factor occurs

Let

```text
P(X)=product_(m=0)^(B-1)(X-m),       B=2L+1.       (2.1)
```

The actual lower-chart columns of Notes 1001--1002 are coefficients of

```text
P(D_z)^nu T_h,
P(D_z)^h(T_(h+1)+zT_h),                              (2.2)
```

where `nu=max(1,h)`.  After the spectral binomial transform, extraction of
a fixed angular layer turns the first frequency into polynomial factors in
`z`, while the second frequency remains `exp(vz)`.  At a root `v=m` of
`P`, one has

```text
P(D_z)^h(z^k exp(mz))
 =exp(mz) P(D_z+m)^h z^k=0       for k<h,          (2.3)
```

because `P(D_z+m)` has zero constant term and therefore lowers polynomial
degree at least once.  The layer and coupling coefficients occurring in
(2.2) have precisely this degree bound.  Consequently every lower spectral
polynomial vanishes at every `v=m`, identically in `u`, and therefore

```text
S(lambda^-)_(e,d)=P(v) G_(e,d)(u,v).               (2.4)
```

The quotient is unique because `P(v)` is monic.  Reflection gives

```text
S(lambda^+)_(e,d)=P(u) G^+_(e,d)(u,v).             (2.5)
```

In general (2.4) is **not** divisible by `P(v)^2`, even when the chart
formula contains `P(D_z)^h` with large `h`.  The lower powers of `P(v)` are
created by the derivatives of `P` in the Weyl expansion.  Thus

```text
chart Weyl depth h != frequency-grid intersection order.  (2.6)
```

## 3. Reflection identifies the two carriers

For `a=1`, row reflection is

```text
rho(lambda)_(q,n)=lambda_(q,-n).                  (3.1)
```

Changing `p<->r` directly in (1.1) gives

```text
S(rho lambda)_(-e,d)(v,u)=S(lambda)_(e,d)(u,v).   (3.2)
```

After monic division by `P(u)` and `P(v)`, respectively,

```text
G^+_(-e,d)(v,u)=G_(e,d)(u,v).                    (3.3)
```

Therefore a reflected lower/upper pair is not merely two torsion classes
with matching dimensions: it has one literal compatible carrier family
`G` across all rectangle amplitudes.

## 4. The quotient-data Koszul map and its sign

Write a grid decomposition as

```text
F=P(u)A+P(v)C.                                    (4.1)
```

With `gamma_u` ordered before `gamma_v`, the carrier `G` has degree-two
boundary

```text
d_2(G)=-P(v)G gamma_u+P(u)G gamma_v.              (4.2)
```

Equation (4.1) sends (4.2) to zero identically.  Under the chart
interpretation, `gamma_u` is the upper quotient and `gamma_v` the lower
quotient.  Equations (2.4)--(3.3) show that the actual reflected Hermite
pair supplies exactly these two pure quotient components with the same
`G`.  Reflection exchanges the degree-one generators and sends their wedge
to its negative, so no additional ad hoc sign is available or needed.

This closes the missing identification in Section 6 of Note 1007 **at the
spectral quotient-data level**.  It does not claim that multiplication by
`u` or `v` is already a native endomorphism of the finite Hermite row
lattice.  The chain target is the quotient-pair presentation (4.1), whose
map to row functionals is mediated by the injective spectral transform.

## 5. Exact computation

Run

```text
python tools/check-actual-chart-grid-carriers.py
```

The checker constructs (1.1) directly from the actual rational Hermite
columns and performs monic bivariate division.  It verifies, for

```text
L=1,2,3;
layer h=0,2;
coupling h=3,4 at shifts q=0,1,                    (5.1)
```

that:

1. every lower polynomial is divisible by the single factor `P(v)`;
2. every reflected upper polynomial is divisible by `P(u)`;
3. the quotient carriers agree after `(i,j,u,v)<->(j,i,v,u)`;
4. multiplying the quotient back recovers the original polynomial exactly.

Exploratory exact division also shows that `P(v)^2` already fails for
`L=1,h=2` and for the tested `h=3,4` coupling columns.  This is evidence for
the correction (2.6), not a numerical approximation.

## 6. Remaining comparison theorem

The next required statement is now narrower and correctly formulated.
Let `Q_T` be the finite module of compatible quotient families `(A,C)` in
(4.1), and let `Rel_T` be the actual Hermite relation space.  Prove that

```text
Q_T / im d_2  -> Rel_T,
(A,C) |-> S^(-1)(P(u)A+P(v)C),                    (6.1)
```

is a filtered isomorphism onto the unsaturated relation space, with the
layer/coupling columns giving a triangular generating set.  Proposition
1.1 proves uniqueness whenever the inverse exists; Notes 1001--1002 and
Sections 2--4 construct the required images for all displayed generators.
What remains is surjectivity and a uniform triangular inverse, including
the `L=4` even-coupling correction of Note 1004.

Only after (6.1) is proved may the frequency-grid Koszul block be tensored
with the amplitude parity/vertex Koszul complex and passed to the integral
SDR/HPL stage.
