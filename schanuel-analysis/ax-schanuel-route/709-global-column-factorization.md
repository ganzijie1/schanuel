# 709. Global column factorization and the remaining independence lemma

The coefficient formula used by the missing-edge/tanh normal form is the
coefficient extraction of the following formal series.  Put

```text
u(A) = A^2 phi(A^2),       v(B) = B^2 phi(B^2),
P(A,B) = A(1+AB)/B,        Q(A,B) = B(1+AB)/A,
```

where `phi(S)=2*tanh(sqrt(S)/2)/sqrt(S)`.  The column indexed by
`(i,j,c,d)` is exactly

```text
F_(i,j,c,d)(A,B)
 = A^L B^L u(A)^c v(B)^d P(A,B)^i Q(A,B)^j.
```

Indeed, expanding the right hand side gives

```text
A^(L+2c+i-j) B^(L+2d-i+j)
  phi(A^2)^c phi(B^2)^d (1+AB)^(i+j),
```

and coefficient extraction in `A,B` is exactly the matrix formula used by
`analyze-missing-edge-greedy-allocation.py`.

## Consequence

The global endpoint problem can be stated without a row-allocation choice:

> For every `L`, the finite family
>
> ```text
> {F_(i,j,c,d) : 1<=i<=L, 0<=j<=L, 0<=c,d<=2L}
> ```
>
> is linearly independent in `Q[[A,B]]`.

If this independence lemma is proved, finite-dimensionality of the span gives
a finite coefficient minor automatically.  The bicone/Hall construction is
then only needed if one insists on the stronger prescribed-cutoff and
filtered endpoint certificate.

## Computation

Using the exact coefficient matrix modulo `1000003`, the complete row space
has full column rank in the first four degrees:

```text
L=1: 18/18
L=2: 150/150
L=3: 588/588
L=4: 1620/1620
```

By contrast, the deterministic disjoint-fibre row allocator loses rank for
`L>=2`.  Therefore that loss is an allocation artefact, not evidence against
the factorized independence statement.

## Concrete next lemma

After splitting by the parity of `A` and `B`, the problem reduces to proving
linear independence of the unit-deformed diagonal family

```text
u^c v^d E_s(x(u)y(v))
```

and its odd companion, where `x` and `y` are the compositional inverses of
`u=x phi(x)` and `v=y phi(y)`, and `E_s/O_s` are the even/odd parts of
`(1+sqrt(xy))^s`.  This is the precise global algebraic lemma still missing
from the filtered proof.  The nontrivial coefficients of `phi` are essential:
replacing `phi` by `1` drops the ranks already at `L=2`.

The statement is now separated from the arithmetic AFT gap: proving it would
close the global endpoint-faithfulness part, but would still not construct the
nonconstant isolated-fibre arithmetic evaluation functional.
