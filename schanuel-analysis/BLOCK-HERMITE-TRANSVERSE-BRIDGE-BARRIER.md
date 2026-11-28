# Block-Hermite barrier for the transverse bridge

## 1. Why several orbit points are necessary

The coefficient space of

```text
P(Z,W)=sum_(0<=i<=A,0<=j<=B) a_(i,j) Z^i W^j
```

has dimension

```text
R=(A+1)(B+1)=N^(t_0+t_1+o(1)).
```

At one point, the values `D^kP`, `0<=k<K`, give at most `K` independent
linear functionals. Roy supplies `K=N^(s_0+o(1))`. Every admissible tuple
satisfies

```text
s_0<u<(1+t_0+t_1)/2<t_0+t_1,
```

where the last inequality follows from `u>1`. Hence `K=o(R)`. The horizontal
derivatives in the fixed-node spectral inversion cannot be recovered from
the available `D`-jets at that node alone.

## 2. The full multi-node interpolation matrix

Use the orbit points `z_m=m log 2`, `0<=m<L`, and the jets `0<=k<K`, with

```text
K L=R.
```

On the exponential-polynomial basis

```text
phi_(i,j)(z)=z^i exp(jz),
```

the interpolation matrix is

```text
M[(m,k),(i,j)]=phi_(i,j)^(k)(m log 2).          (1)
```

This is the double-confluent limit of `det(exp(x_p y_q))`: the row nodes
`m log 2` have multiplicity `K`, while the spectral nodes `j` have
multiplicity `A+1`.

## 3. Confluent HCIZ exponent

Put

```text
ell=t_0+t_1-s_0,  so L=N^(ell+o(1)).
```

The cross-cluster row Vandermonde contributes

```text
(1/2+o(1)) R^2 log L,
```

and the spectral Vandermonde contributes

```text
(1/2+o(1)) R^2 log B.
```

The universal superfactorial denominator contributes

```text
-(1/2+o(1)) R^2 log R.
```

Derivative normalization inside the clusters is only
`O(RK log K+RA log A)=o(R^2 log N)`, because both `K` and `A` are `o(R)`.
The HCIZ integral has logarithm at most

```text
O(R L B)=o(R^2),
```

since `B/K=N^(t_1-s_0)=o(1)`.

Consequently the leading normalized determinant exponent is

```text
-(1/2)(s_0-t_1+o(1)) R^2 log N.                (2)
```

Roy admissibility gives `s_0>h>=2t_1`, so the coefficient in (2) is
strictly negative.

## 4. It dominates all small-column gain

Even if all `R` selected rows receive the full Roy smallness `exp(-N^u)`,
their total logarithmic gain has scale

```text
R N^u=N^(t_0+t_1+u+o(1)).                      (3)
```

But `u<t_0+t_1`, so (2), whose power is `2(t_0+t_1)`, dominates (3).
Thus full Hermite recovery of every coefficient of `P` is more ill-conditioned
than the available smallness can pay for.

Small symbolic determinants already exhibit the nontrivial residual
polynomials in `log 2`, for example

```text
(A,B,K,L)=(1,1,2,2):  1-2(log 2)^2,
(2,1,3,2):           -2((log 2)^4-12(log 2)^3+12(log 2)^2-2).
```

So the determinant does not simplify to a harmless monomial even before the
asymptotic conditioning loss.

## 5. Correct remaining target

The fixed-node spectral inversion remains a valid low-height algebraic
identity, but its horizontal derivatives cannot be supplied by full orbit
interpolation. The next bridge must recover only the rank-one certificate
quotient direction, or an `O_G(A)`-dimensional curve quotient, without
reconstructing the `R=AB` coefficient directions.

Equivalently, one needs a quotient-specific observability theorem whose
determinant dimension is `O_G(A)`, while retaining the cheap spectral
normalization `O(B log A+B log B)`. Any argument that first inverts the whole
exponential-polynomial system necessarily encounters (2).

