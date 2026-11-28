# Roy linear-prime returned-factor bound

Date: 2026-11-26

## 1. Result

For the primitive linear-prime endpoint of
`ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md`, the primitive returned factor is
automatically subcritical on the active Roy tuple.  No determinant or
growing-rank Hadamard bound is needed.

Let the selected polynomial be

```text
P(Z,W)=sum_(i<=A,j<=J) p_(i,j) Z^i W^j,
deg_Z P=A,       H(P)=max |p_(i,j)|.                       (1.1)
```

The derivative collar contains, for every node `m`, the source label
`(m,k,n,a,epsilon)=(m,0,0,A,0)`.  Its endpoint column is the pure constant

```text
c_m=A! Q(3*2^m),       Q(W)=sum_(j<=J) p_(A,j)W^j.        (1.2)
```

The polynomial `Q` is nonzero and has degree at most `J`.  The `J+1` integers
`3*2^m`, `0<=m<=J`, are distinct, so at least one `c_m` is nonzero.  Since
that source column is killed by the deleted-constant-row map `B_N`, the image
ideal of the constant row on `ker B_N` contains `c_m`.  Therefore its positive
generator satisfies

```text
a_N divides c_m,       log a_N<=log|c_m|.                 (1.3)
```

This statement uses the same selected `P`; it makes no canonical replacement
and no assumption about other kernel vectors.

## 2. Height bound

For the node selected above, `m<=J`, and hence

```text
log|c_m|
 <= log(A!)+log(J+1)+log H(P)+J log 3+J m log 2
 <= A log(max(2,A))+log H(P)+O(J^2+J).                    (2.1)
```

The active Roy parameters are

```text
A=N^(t_0+o(1)),       t_0=6/5,
J=N^(t_1+o(1)),       t_1=3/5,
log H(P)<=N,
u=27/20.                                                   (2.2)
```

Thus `2t_1=t_0=6/5` and

```text
log a_N=O(N^(6/5+o(1)))=o(N^(27/20)),
u-t_0=3/20.                                                (2.3)
```

The returned-factor component of AFREC/SKI is therefore closed for every
primitive homogeneous linear relation prime on the leading-coefficient
stratum `deg_Z P=A`.

## 3. Pure-column localized SKI

There is a stronger conclusion for the ordinary endpoint pair.  Fix a node
`m<=J` for which `c_m!=0`, and let `e_m` be its source basis vector.  Write the
endpoint as

```text
M_N=[c_N;B_N],       M_N e_m=c_m E,       B_N e_m=0.       (3.1)
```

Over `R=Z[1/c_m]`, define

```text
P_m=I-e_m c_N/c_m.                                      (3.2)
```

Then, literally,

```text
P_m^2=P_m,       P_m e_m=0,       B_N P_m=B_N,
M_N P_m=[0;B_N].                                        (3.3)
```

Since `e_m` is a standard source basis vector, the columns

```text
e_m,       e_j-(c_N(e_j)/c_m)e_m       (j!=m)            (3.4)
```

form an `R`-basis of determinant `+/-1`.  Their exact common denominator is

```text
D_m=lcm_(j!=m) |c_m|/gcd(|c_m|,c_N(e_j)),
D_m divides |c_m|.                                      (3.5)
```

Thus the ordinary simultaneous SKI/common-bulk endpoint has

```text
a_N divides |c_m|,       D_m divides |c_m|,
log|a_N D_m| <= 2 log|c_m| = o(N^u).                    (3.6)
```

This closes the previously open *unrestricted endpoint-localization* cost for
the primitive linear-prime family.  It uses the same selected `P`, not a
canonical replacement.

The qualification is essential.  In general `P_m` does not commute with the
source lowering: differentiation sends positive target coefficients into the
constant row.  Hence (3.2) does not yet give a lowering-stable common-bulk
complement for the complete folded production complex.  The actual FFR
homotopy and weighted T2 identification remain separate obligations.

## 4. Status

```text
nonzero pure constant collar column exists                 PROVED;
a_N divides one explicit same-P collar value               PROVED;
log a_N=o(N^u), margin 3/20                                PROVED;
ordinary endpoint D_m divides the same collar value        PROVED;
ordinary endpoint log|a_N D_m|=o(N^u)                      PROVED;
lowering-stable folded-complex complement                    OPEN;
actual FFR truncation homotopy                               OPEN;
FREA / Gate I                                               OPEN;
Schanuel                                              NOT CLAIMED.
```

Run

```text
python computations/check_roy_linear_prime_return_factor_bound.py
```

for exact root-count samples, divisibility samples and the exponent ledger.
