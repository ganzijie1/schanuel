# Spectral-annihilator descent

## 1. An exact tangent-only operator

Let

```text
C_B(T)=product_(j=0)^B (T-j) in Z[T].
```

For a spectral component `P_j(Z)W^j`,

```text
C_B(D)(P_j(Z)W^j)
 =W^j C_B(partial_Z+j)P_j(Z).                  (1)
```

The factor of `C_B(partial_Z+j)` corresponding to the root `j` is exactly
`partial_Z`. Hence (1) lowers the `Z`-degree of every nonzero spectral
component by at least one:

```text
deg_Z C_B(D)P <= deg_Z P-1.                    (2)
```

If a component has top `Z`-degree `A`, its new leading coefficient is
multiplied by

```text
A (-1)^(B-j) j! (B-j)!,
```

so the drop is exactly one until that component is exhausted.

## 2. Roy smallness is preserved

Write `C_B(T)=sum_l c_l T^l`. Since `C_B(D)` commutes with `D`, at every Roy
node

```text
(D^k C_B(D)P)(node)=sum_(l=0)^(B+1) c_l
                     (D^(k+l)P)(node).          (3)
```

Thus no horizontal derivative is introduced. Formula (3) is an integral
linear combination of the already controlled tangent jets.

Moreover,

```text
||C_B||_1 <= product_(j=0)^B (1+j)=(B+1)!.
```

For

```text
r=floor((K-1)/(B+1)),  P^[r]=C_B(D)^r P,
```

only jets of order below `K` are used and

```text
deg_Z P^[r] <= A-r,
log ||C_B^r||_1=O(r B log B)=O(K log B).        (4)
```

At Roy scale the loss in (4) is `N^(s_0+o(1))=o(N^u)`. The original exact
origin order `T=N^(u-o(1))` decreases by at most `K=o(T)`, so the critical
origin filtration also survives.

## 3. Limitation

Roy admissibility gives

```text
r=N^(s_0-t_1+o(1)),
s_0-t_1<t_0,
```

the latter because `s_0<u<t_0+t_1`. Therefore `r=o(A)`: the available jets
do not permit iterating the descent all the way to a constant. This is the
operator-theoretic form of the earlier dimension barrier.

Nevertheless, (3) is useful for the differential subresultant problem. It
provides a root-separation-free, low-height Krylov transformation which
removes `r` additive degrees while preserving every small-value and origin
constraint. Any proof of the additive primitive differential-Bezout bound
should be invariant under this descent.

